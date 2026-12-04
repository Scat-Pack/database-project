import sqlite3
import pathlib import Path
import pandas as pd
import streamlit as st 


st.set_page_config(page_title="Volunteer Service Portal", layout='wide')
DB = Path(__file__).with_name('vst.data.db')

def connect():
    conn = sqlite3.connect(DB)
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def initialize():
    with connect() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS VOLUNTEER (
            Volunteer_ID TEXT PRIMARY KEY,
            First_Name TEXT NOT NULL,
            Last_Name TEXT NOT NULL,
            Email TEXT NOT NULL,
            Phone TEXT NOT NULL
        )''')

        conn.execute('''CREATE TABLE IF NOT EXISTS SERVICE_ACTIVITY (
            Activity_ID TEXT PRIMARY KEY,
            Name TEXT NOT NULL,
            Description TEXT NOT NULL,
            Location NOT NULL
        )''')

        conn.execute('''CREATE TABLE IF NOT EXISTS ACTIVITY_SESSION (
            Session_ID TEXT PRIMARY KEY,
            Date TEXT NOT NULL,
            Location TEXT NOT NULL,
            Start_Time TEXT NOT NULL,
            End_Time TEXT NOT NULL,
            FOREIGN KEY (Activity_ID) REFERENCES SERVICE_ACTIVITY(Activity_ID)
        )''')

        conn.execute('''CREATE TABLE IF NOT EXISTS RECORDS (
            Participate_ID TEXT PRIMARY KEY,
            Hours_Served TEXT NOT NULL,
            FOREIGN KEY (Volunteer_ID) REFERENCES VOLUNTEER(Volunteer_ID),
            FOREIGN KEY (Session_ID) REFERENCES ACTIVITY_SESSION(Session_ID)
        )''')

        count = conn.execute('SELECT COUNT(*) FROM VOLUNTEER').fetchone()[0]
        if count == 0:
            conn.executemany('INSERT INTO VOLUNTEER VALUES (?, ?, ?, ?, ?)', [
                ('V01', 'John', 'Smith', 'johnsmith302@gmail.com', '313-219-0948'),
                ('V02', 'Maria', 'Genesis', 'mgenzis12@gmail.com', '404-354-1924'),
                ('V03', 'Marcus', 'Williams', 'mwilliams125@yahoo.com', '727-123-7645'),
                ('V04', 'Kevon', 'Woody', 'kwoodz89@gmail.com', '414-435-8656'),
                ('V05', 'Jane', 'Mitchell', 'janemitch72@gmail.com', '209-345-1010')

            ])
        service_count = conn.execute('SELECT COUNT(*) FROM SERVICE_ACTIVITY').fetchone()[0]
        if service_count == 0:
            conn.executemany('INSERT INTO SERVICE_ACTIVITY VALUES (?, ?, ?, ?)', [
                ('A1', 'Clean Up The Neighborhood', 'Neighborhood clean-up, perserving communities.', 'West-End, Atlanta, GA.'),
                ('A2', 'Piedmont Park Preservent', "Here to keep up the maintance of Atlanta's Piedmont Park.", 'Midtown, Atlanta, GA.'),
                ('A3', 'Feeding the Unfortunate', 'Donating food and meals to the community who may have none to eat/unfortunate to get food.', 'Atlanta, GA'),
                ('A4', 'ATL Xmas Drive', 'Giving gifts to the unfortunate youth for Christmas.', 'Atlanta, GA'),
                ('A5', 'Planting Trees', 'Planting trees in nearby parks.', 'Atlanta, GA' )
            ])
        session_count = conn.execute('SELECT COUNT(*) FROM ACTIVITY_SESSION').fetchone()[0]
        if session_count == 0:
            conn.executemany('INSERT INTO SERVICE_ACTIVITY VALUES (?, ?, ?, ?, ?, ?)', [
                ('S1', 'A1', '12/19/26', 'West-End, Atlanta, GA.', '10:00 AM', '2:00 PM'),
                ('S2', 'A4', '12/24/26', 'Atlanta, GA', '4:00 PM', '7:00 PM'),
                ('S3', 'A3', '12/30/26', 'Atlanta, GA', '12:30 PM', '3:00 PM'),
                ('S4', 'A2', '1/5/27', 'Midtown, Atlanta, GA', '11:00 AM', '1:30 PM'),
                ('S5', 'A5', '3/10/27', 'Atlanta, GA', '2:00 PM', '4:00 PM')
            ])
        record_count = conn.execute('SELECT COUNT(*) FROM RECORDS').fetchone()[0]
        if record_count == 0:
            conn.executemany('INSERT INTO RECORDS VALUES (?, ?, ?, ?)', [
                ('P1', 'V01', 'S1', '3'),
                ('P2', 'V02', 'S3', '2.3'),
                ('P3', 'V03', 'S1', '2'),
                ('P4', 'V04', 'S4', '2')
                ('P5', 'V05', 'S2', '1.3')
                
            ])
def load_data():
    with connect() as conn:
        return pd.read_sql_query('SELECT Volunteer_ID, First_Name, Last_Name, Email, Phone FROM VOLUNTEER ORDER BY Last_Name')

initialize()
st.title('Volunteer Service Tracking Directory')
st.caption('The tracking of Volunteers and their hours.Atlanta, GA based')

st.sidebar.title('Navigation')
menu = st.sidebar.radio(
    'Select one of the following options.'
    ['Home Page', 'Volunteer Directory', 'Service Activity Opportunties', "Session's", "Record's"]
)

