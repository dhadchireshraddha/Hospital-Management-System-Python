import json

patients = []


def save_data():

    with open("patients.json", "w") as file:
        json.dump(patients, file, indent=4)

    print("Data Saved Successfully!")


# Function to Save Data
def save_data():

    with open("patients.json", "w") as file:
        json.dump(patients, file, indent=4)
    import os
    print(os.getcwd())


# Function to Add Patient

def add_patient():
     
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Patient Age: ")
    gender = input("Enter Gender: ")
    contact = input("Enter Contact Number: ")
    symptoms = input("Enter Symptoms: ").lower()
     
    patients.append(patients)
    save_data
    print("\nPatient Added Successfully!")
    # Disease and Recommendation Logic
    if "fever" in symptoms:
        disease = "Viral Fever"
        doctor = "General Physician"
        test = "Blood Test"

    elif "skin allergy" in symptoms:
        disease = "Skin Allergy"
        doctor = "Dermatologist"
        test = "Allergy Test"

    elif "chest pain" in symptoms:
        disease = "Heart Problem"
        doctor = "Cardiologist"
        test = "ECG Test"

    elif "headache" in symptoms:
        disease = "Migraine"
        doctor = "Neurologist"
        test = "CT Scan"

    elif "cough" in symptoms:
        disease = "Respiratory Infection"
        doctor = "Pulmonologist"
        test = "Chest X-Ray"

    else:
        disease = "Unknown"
        doctor = "Consult General Doctor"
        test = "General Checkup"

    # Store Patient Data
    patients
def view_patients():

    if len(patients) == 0:
        print("\nNo patient records found.")

    else:
        print("\n===== Patient Records =====")

        for patient in patients:

            print("\nPatient ID:", patient["Patient ID"])
            print("Name:", patient["Name"])
            print("Age:", patient["Age"])

# Function to Search Patient
def search_patient():

    search_id = input("Enter Patient ID to Search: ")

    found = False

    for patient in patients:

        if patient["Patient ID"] == search_id:

            print("\nPatient Found!")
            print("Name:", patient["Name"])
            print("Disease:", patient["Disease"])
            print("Doctor:", patient["Doctor"])
            print("Suggested Test:", patient["Test"])

            found = True
            break

    if not found:
        print("\nPatient not found.")


# Function to Delete Patient
def delete_patient():

    delete_id = input("Enter Patient ID to Delete: ")

    found = False

    for patient in patients:

        if patient["Patient ID"] == delete_id:

            patients.remove(patient)

            print("\nPatient Record Deleted Successfully!")

            found = True
            break

    if not found:
        print("\nPatient not found.")


# Main Program
while True:

    print("\n===== Hospital Management System =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Delete Patient")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()

    elif choice == "2":
       view_patients()
    elif choice == "3":
        search_patient()

    elif choice == "4":
        delete_patient()

    elif choice == "5":
        print("\nExiting Program...")
        break

    else:
        print("\nInvalid Choice. Please try again.")