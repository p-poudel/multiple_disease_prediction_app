import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# loading the saved models
diabetes_model = pickle.load(open('trained_models/diabetes_model.sav', 'rb'))
diabetes_scaler = pickle.load(open('trained_models/diabetes_scaler.sav', 'rb'))
heart_disease_model = pickle.load(open('trained_models/heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open('trained_models/parkinsons_model.sav', 'rb'))
parkinsons_scaler = pickle.load(open('trained_models/parkinsons_scaler.sav', 'rb'))


# sidebar for navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Parkinsons Disease Prediction'],
                            icons=['activity', 'heart', 'person'],
                            default_index=0)
    
 # Diabetes Predicaton Page
if (selected == 'Diabetes Prediction'):

        #page title
        st.title('Diabetes Prediction Using ML')

        #getting the input data from the user
        # columns for input fields\
        col1, col2, col3 = st.columns(3)

        with col1:
            Pregnancies = st.text_input('Number of Pregnencies')
        with col2:
            Glucose = st.text_input('Glucose Level')
        with col3:
            BloodPressure = st.text_input('Blood Pressure Value')
        with col1:
            SkinThickness = st.text_input('Skin Thickness Value')
        with col2:
            Insulin = st.text_input('Insulin Level')
        with col3:
            BMI = st.text_input('BMI Value')
        with col1:
            DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function Value')
        with col2:
            Age = st.text_input('Age of the Person')

        #code for Prediction
        diab_diagnosis = ''

        #creating a button for Prediction
        if st.button('Diabetes Test Result'):
            #scaling the input data
            diab_pred = diabetes_scaler.transform([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
            diab_prediction = diabetes_model.predict(diab_pred)

            if (diab_prediction[0] == 1):
                diab_diagnosis = 'The person is diabetic'
            else:
                diab_diagnosis = 'The person is not diabetic'
            
        st.success(diab_diagnosis)

if (selected == 'Heart Disease Prediction'):

        #page title
        st.title('Heart Disease Prediction Using ML')

        #getting the input data from the user
        # columns for input fields
        col1, col2, col3 = st.columns(3)

        # heart disease dataset columns
        # age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,
        with col1:
            age = st.text_input('Age')
        with col2:
            sex = st.text_input('Sex')
        with col3:
            cp = st.text_input('Chest Pain types')
        with col1:
            trestbps = st.text_input('Resting Blood Pressure')
        with col2:
            chol = st.text_input('Serum Cholestoral in mg/dl')
        with col3:
            fbs = st.text_input('Fasting Blood Sugar > 120 mg/dl')
        with col1:
            restecg = st.text_input('Resting Electrocardiographic results')
        with col2:
            thalach = st.text_input('Maximum Heart Rate achieved')
        with col3:
            exang = st.text_input('Exercise Induced Angina')
        with col1:
            oldpeak = st.text_input('ST depression induced by exercise')
        with col2:
            slope = st.text_input('Slope of the peak exercise ST segment')
        with col3:
            ca = st.text_input('Major vessels colored by flourosopy')
        with col1:
            thal = st.text_input('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect')
        
        #code for Prediction
        heart_diagnosis = ''
        #creating a button for Prediction
        if st.button('Heart Disease Test Result'):
            input_data = [[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]]
            heart_prediction = heart_disease_model.predict(input_data)
            if (heart_prediction[0] == 1):
                heart_diagnosis = 'The person is having heart disease'
            else:
                heart_diagnosis = 'The person does not have any heart disease'
        st.success(heart_diagnosis)
            

if (selected == 'Parkinsons Disease Prediction'):

        #page title
        st.title('Parkinsons Disease Prediction Using ML')

        #getting the input data from the user
        # columns for input fields
        col1, col2, col3 = st.columns(3)

        # Parkinsons dataset columns
        # name,MDVP:Fo(Hz),MDVP:Fhi(Hz),MDVP:Flo(Hz),MDVP:Jitter(%),MDVP:Jitter(Abs),MDVP:RAP,MDVP:PPQ,Jitter:DDP,MDVP:Shimmer,MDVP:Shimmer(dB),Shimmer:APQ3,Shimmer:APQ5,MDVP:APQ,Shimmer:DDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE
        with col1:
            MDVP_Fo_Hz = st.text_input('MDVP:Fo(Hz)')
        with col2:
            MDVP_Fhi_Hz = st.text_input('MDVP:Fhi(Hz)')
        with col3:
            MDVP_Flo_Hz = st.text_input('MDVP:Flo(Hz)')
        with col1:
            MDVP_Jitter_percent = st.text_input('MDVP:Jitter(%)')
        with col2: 
            MDVP_Jitter_Abs = st.text_input('MDVP:Jitter(Abs)')
        with col3:
            MDVP_RAP = st.text_input('MDVP:RAP')
        with col1:
            MDVP_PPQ = st.text_input('MDVP:PPQ')
        with col2:
            Jitter_DDP = st.text_input('Jitter:DDP')
        with col3:
            MDVP_Shimmer = st.text_input('MDVP:Shimmer')
        with col1:
            MDVP_Shimmer_dB = st.text_input('MDVP:Shimmer(dB)')
        with col2:
            Shimmer_APQ3 = st.text_input('Shimmer:APQ3')
        with col3:
            Shimmer_APQ5 = st.text_input('Shimmer:APQ5')
        with col1:
            MDVP_APQ = st.text_input('MDVP:APQ')
        with col2:
            Shimmer_DDA = st.text_input('Shimmer:DDA')
        with col3:
            NHR = st.text_input('NHR')
        with col1:
            HNR = st.text_input('HNR')
        with col2:
            RPDE = st.text_input('RPDE')
        with col3:
            DFA = st.text_input('DFA')
        with col1:
            spread1 = st.text_input('spread1')
        with col2:
            spread2 = st.text_input('spread2')
        with col3:
            D2 = st.text_input('D2')
        with col1:
            PPE = st.text_input('PPE')

        #code for Prediction
        parkinsons_diagnosis = ''

        # creating a button for Prediction
        if st.button('Parkinsons Test Result'):
            # scaling the input data
            parkinsons_pred = parkinsons_scaler.transform([[MDVP_Fo_Hz, MDVP_Fhi_Hz, MDVP_Flo_Hz, MDVP_Jitter_percent, MDVP_Jitter_Abs, MDVP_RAP, MDVP_PPQ, Jitter_DDP, MDVP_Shimmer, MDVP_Shimmer_dB, Shimmer_APQ3, Shimmer_APQ5, MDVP_APQ, Shimmer_DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]])
            parkinsons_prediction = parkinsons_model.predict(parkinsons_pred)

            if (parkinsons_prediction[0] == 1):
                parkinsons_diagnosis = 'The person has Parkinsons disease'
            else:
                parkinsons_diagnosis = 'The person does not have Parkinsons disease'
        st.success(parkinsons_diagnosis)