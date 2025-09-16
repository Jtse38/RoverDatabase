import streamlit as st
import pandas as pd
import os

os.makedirs("images", exist_ok=True)

st.title("Rover Progress tracking machine airtag finder")
st.divider()
#coneect to databade
database = pd.read_excel("Rover Database.xlsx")

#st.dataframe(database)

date = st.date_input("Enter the date: ")
mood = st.selectbox("Select a mood",["happy","sad","Nervous","Angry"])
tp = st.slider("How many Tricks do you do",min_value=1,max_value=10)
walkdur = st.slider("How long are your walks?(minutes)",min_value=1,max_value=100)
walks = st.slider("How many walks do you do",min_value=1,max_value=10)
sleepdur = st.slider("How long are naps during the day?(minutes)",min_value=1,max_value=200)
image = st.file_uploader("Upload an image", type=["png","jpg","jpeg"])
if not image:
    image = st.camera_input("Take a photo")

st.divider()
st.header("Add Rover data into Database")
if st.button("Add Entry"):

    photo = ""
    if image:
        photo = f"images/{image.name}"
        with open(photo, "wb") as f:
            f.write(image.getbuffer())

    new_row = {
        "Date": str(date),
        "Mood": mood,
        "Trick Performance": tp,
        "Walk Duration": walkdur,
        "Walks": walks,
        "Sleep Duration": sleepdur,
        "Photo":photo
    }

    #Add t databas
    database.loc[len(database)] = new_row

    #update database
    database.to_excel("Rover Database.xlsx",index=False)

    st.success("Data added to database")

st.divider()
st.header("View Data")
if st.button("View Data"):
    st.dataframe(database)

st.divider()
st.header("Clear Data")
if st.button("Clear Data"):
    database = pd.DataFrame(columns=database.columns)
    database.to_excel("Rover Database.xlsx",index=False)
    st.warning("Data Cleared")

st.divider()
st.header("View Data per Day")
selected_date = st.date_input("Choose a date")
if st.button("View Data Info"):
    filtered = database.loc[database["Date"] == str(selected_date)]
    if filtered.empty:
        st.warning("No data found")
    else:
        for index, row in filtered.iterrows():
            st.write(f"The date today is:{row['Date']}")
            st.write(f"Today Rover feels: {row['Mood']}")
            st.write(f"Rover performed: {row['Trick Performance']} tricks.")
            st.write(f"Rover went on: {row['Walks']} walks.")
            st.write(f"Rover slept for: {row['Sleep Duration']} minutes.")
            st.write(f"Rover walked for: {row['Walk Duration']} minutes.")
            if row["Photo"]:
                st.image(row['Photo'], caption="Rover Today look like")