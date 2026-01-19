import os
import shutil
import pandas as pd
from fastapi import FastAPI, UploadFile, File, WebSocket, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import json
import re

app = FastAPI()

# 1. ALLOW CORS: This fixes the "Failed to fetch" / Access Blocked error
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage for user-uploaded files
FILES_MAP = {
    "BW_TEMP": "user_bw_temp.xlsx",
    "BW_MAP": "user_bw_map.xlsx",
    "DW_TEMP": "user_dw_temp.xlsx",
    "DW_MAP": "user_dw_map.xlsx"
}

import re # Make sure this is at the top of your file

def extract_user_data():
    all_rows = []
    q_lookup = {"Jun": "Q1", "Sep": "Q2", "Dec": "Q3", "Mar": "Q4"}
    
    for key in ['BW', 'DW']:
        m_p = FILES_MAP[f"{key}_MAP"]
        t_p = FILES_MAP[f"{key}_TEMP"]
        
        if os.path.exists(m_p) and os.path.exists(t_p):
            try:
                df_map = pd.read_excel(m_p, engine='openpyxl')
                df_temp = pd.read_excel(t_p, engine='openpyxl')
                
                df_map['State_Key'] = df_map['State'].astype(str).str.strip().str.upper()
                valid_combos = df_temp[['State', 'Quarter']].dropna().drop_duplicates().values
                
                for state_val, period in valid_combos:
                    p_str = str(period).strip()
                    month = p_str.split('-')[0] if '-' in p_str else p_str
                    
                    # --- FIXED YEAR EXTRACTION ---
                    # This looks for exactly 4 digits representing years 2000-2099
                    year_match = re.findall(r'20\d{2}', p_str)
                    # We take the last match to avoid issues like '312025' 
                    year = year_match[-1] if year_match else "2026"
                    
                    qtr = q_lookup.get(month, "Unknown")
                    state_key = str(state_val).strip().upper()
                    state_map = df_map[df_map['State_Key'] == state_key]
                    
                    for _, row in state_map.iterrows():
                        metric = str(row.get('Column Names', '')).strip()
                        if not metric or metric.lower() == 'nan': continue
                        rng = str(row.get('Range', '')).strip()
                        avail = 1 if rng and rng.lower() != "nan" else 0
                        
                        all_rows.append({
                            'State': str(state_val).strip(),
                            'Source': key, 
                            'Year': year, 
                            'Quarter': qtr,
                            'Metric': metric, 
                            'Presence': avail
                        })
            except Exception as e:
                print(f"Error: {e}")
    return all_rows
@app.get("/")
async def serve_dashboard():
    return FileResponse('index.html')

@app.post("/upload")
async def handle_upload(file_type: str = Form(...), file: UploadFile = File(...)):
    try:
        target_path = FILES_MAP.get(file_type)
        with open(target_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        # Send processed data as soon as the user enters the dashboard page
        data = extract_user_data()
        await websocket.send_text(json.dumps(data))
        while True:
            await websocket.receive_text() # Keep connection alive
    except Exception:
        pass

if __name__ == "__main__":
    import uvicorn
    # Start server on port 8080
    uvicorn.run(app, host="127.0.0.1", port=8080)