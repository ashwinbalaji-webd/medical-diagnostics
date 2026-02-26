import os
import sys
import datetime
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from audio_recorder_streamlit import audio_recorder
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

client = OpenAI(api_key='')

# Import our custom agents
from Utils.agents import (
    Cardiologist, Psychologist, Pulmonologist, GeneralDoctor,
    PediatricDoctor, AdultDoctor, Geriatrician, MultidisciplinaryTeam,
    get_age_appropriate_doctor
)

# Load environment variables
load_dotenv(dotenv_path='apikey.env')

# Page configuration
st.set_page_config(
    page_title="AI Medical Diagnostics Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

def transcribe_audio_openai(audio_file):
    """Transcribe audio using OpenAI trancribe"""
    try:
        transcript = client.audio.transcriptions.create(model="gpt-4o-transcribe", file=audio_file, response_format="text")
        return transcript
    except Exception as e:
        st.error(f"Transcription error: {str(e)}")
        return None

def save_audio_file(audio_bytes, file_extension):
    """Save audio bytes to a file with timestamp"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"audio_{timestamp}.{file_extension}"

    with open(f'{file_name}', "wb") as f:
        f.write(audio_bytes)

    return file_name

def transcribe_audio_file(file_path):
    """Transcribe audio file at specified path"""
    try:
        with open(file_path, "rb") as audio_file:
            transcript = transcribe_audio_openai(audio_file)
        return transcript
    except Exception as e:
        st.error(f"Error transcribing audio: {str(e)}")
        return None

def get_specialist_selection(patient_age, symptoms_text):
    """Get specialist selection based on age and symptoms"""
    specialists = []

    # Always include age-appropriate general doctor
    age_doctor = get_age_appropriate_doctor(patient_age, symptoms_text)
    specialists.append(("Age-Appropriate Doctor", age_doctor))

    # Add other specialists based on symptoms or user selection
    available_specialists = {
        "Cardiologist": Cardiologist,
        "Psychologist": Psychologist,
        "Pulmonologist": Pulmonologist,
        "General Doctor": GeneralDoctor
    }

    return specialists, available_specialists

def run_medical_analysis(medical_report, patient_age, selected_specialists):
    """Run medical analysis with selected specialists"""
    agents = {}

    # Create agent instances
    for specialist_name, specialist_class in selected_specialists.items():
        agents[specialist_name] = specialist_class(medical_report, patient_age)

    # Run agents concurrently
    responses = {}
    with ThreadPoolExecutor() as executor:
        futures = {executor.submit(agent.run): name for name, agent in agents.items()}

        progress_bar = st.progress(0)
        completed = 0
        total = len(futures)

        for future in as_completed(futures):
            agent_name = futures[future]
            try:
                response = future.result()
                responses[agent_name] = response
                completed += 1
                progress_bar.progress(completed / total)
            except Exception as e:
                st.error(f"Error with {agent_name}: {str(e)}")
                responses[agent_name] = f"Error: {str(e)}"

    # Generate final diagnosis
    team_agent = MultidisciplinaryTeam(responses)
    final_diagnosis = team_agent.run()

    return responses, final_diagnosis

def main():
    st.title("🏥 AI Medical Diagnostics Assistant")
    st.markdown("### Advanced Medical Analysis with Speech-to-Text Integration")

    # Initialize session state variables
    if "medical_report" not in st.session_state:
        st.session_state.medical_report = ""
    if "patient_name" not in st.session_state:
        st.session_state.patient_name = ""
    if "patient_age" not in st.session_state:
        st.session_state.patient_age = 30

    # Sidebar for patient information
    with st.sidebar:
        st.header("👤 Patient Information")
        st.session_state.patient_name = st.text_input("Patient Name", value=st.session_state.patient_name, placeholder="Enter patient name")
        st.session_state.patient_age = st.number_input("Patient Age", min_value=0, max_value=120, value=st.session_state.patient_age)

        # Age category display
        if st.session_state.patient_age < 18:
            age_category = "👶 Pediatric Patient"
            doctor_type = "Pediatrician"
        elif st.session_state.patient_age >= 65:
            age_category = "👴 Geriatric Patient"
            doctor_type = "Geriatrician"
        else:
            age_category = "👤 Adult Patient"
            doctor_type = "Internal Medicine"

        st.info(f"**Age Category:** {age_category}\n\n**Primary Doctor:** {doctor_type}")

        # Specialist selection
        st.header("🩺 Select Additional Specialists")
        include_cardiologist = st.checkbox("Cardiologist", value=True)
        include_psychologist = st.checkbox("Psychologist", value=True)
        include_pulmonologist = st.checkbox("Pulmonologist", value=True)
        include_general = st.checkbox("General Doctor", value=False)

    # Main content area with tabs
    tab1, tab2, tab3 = st.tabs(["🎙️ Record Audio", "📁 Upload Audio", "⌨️ Type Report"])

    # Record Audio Tab
    with tab1:
        st.header("Record Your Medical Report")
        st.markdown("Click the button below to start recording your medical symptoms and concerns:")

        audio_bytes = audio_recorder(
            text="Click to record",
            recording_color="#e8b62c",
            neutral_color="#6aa36f",
            icon_name="microphone",
            icon_size="2x",
            pause_threshold=30.0,
            energy_threshold=(-1.0, 1.0)
        )

        if audio_bytes:
            st.audio(audio_bytes, format="audio/wav")

            if st.button("🎯 Transcribe Recording", type="primary"):
                with st.spinner("Transcribing audio..."):
                    # Save audio file
                    audio_file = save_audio_file(audio_bytes, "wav")

                    # Transcribe
                    transcript = transcribe_audio_file(audio_file)

                    if transcript:
                        st.success("✅ Transcription completed!")
                        st.subheader("📝 Transcribed Report:")
                        st.session_state.medical_report = st.text_area("Edit if needed:", value=transcript, height=200, key="tab1_transcript")

                        # Clean up audio file
                        # try:
                        #     os.remove(audio_file)
                        # except:
                        #     pass

    # Upload Audio Tab
    with tab2:
        st.header("Upload Audio File")
        st.markdown("Upload an audio file containing your medical report:")

        audio_file = st.file_uploader(
            "Choose audio file",
            type=["mp3", "wav", "m4a", "mp4"],
            help="Supported formats: MP3, WAV, M4A, MP4"
        )

        if audio_file and st.button("🎯 Transcribe Upload", type="primary"):
            with st.spinner("Transcribing uploaded audio..."):
                # Save uploaded file temporarily
                file_extension = audio_file.type.split('/')[-1]
                temp_file = save_audio_file(audio_file.read(), file_extension)

                # Transcribe
                transcript = transcribe_audio_file(temp_file)

                if transcript:
                    st.success("✅ Transcription completed!")
                    st.subheader("📝 Transcribed Report:")
                    st.session_state.medical_report = st.text_area("Edit if needed:", value=transcript, height=200, key="upload_transcript")

                    # Clean up temp file
                    try:
                        os.remove(temp_file)
                    except:
                        pass

    # Type Report Tab
    with tab3:
        st.header("Type Medical Report")
        st.markdown("Enter your medical symptoms and concerns directly:")

        st.session_state.medical_report = st.text_area(
            "Medical Report:",
            value=st.session_state.medical_report,
            placeholder="Describe your symptoms, medical history, current medications, and any concerns...",
            height=200,
            key="typed_report"
        )

    # Analysis Section
    if st.session_state.medical_report and st.session_state.medical_report.strip():
        st.divider()
        st.header("🔬 Medical Analysis")

        # Show patient summary
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Patient:** {st.session_state.patient_name or 'Not specified'}")
        with col2:
            st.info(f"**Age:** {st.session_state.patient_age} years ({age_category.split(' ')[1]} Patient)")

        # Create selected specialists dictionary
        selected_specialists = {}

        # Add age-appropriate doctor
        if st.session_state.patient_age < 18:
            selected_specialists["Pediatrician"] = PediatricDoctor
        elif st.session_state.patient_age >= 65:
            selected_specialists["Geriatrician"] = Geriatrician
        else:
            selected_specialists["Adult Medicine Doctor"] = AdultDoctor

        # Add other selected specialists
        if include_cardiologist:
            selected_specialists["Cardiologist"] = Cardiologist
        if include_psychologist:
            selected_specialists["Psychologist"] = Psychologist
        if include_pulmonologist:
            selected_specialists["Pulmonologist"] = Pulmonologist
        if include_general:
            selected_specialists["General Doctor"] = GeneralDoctor

        st.subheader("👨‍⚕️ Selected Medical Team:")
        specialist_cols = st.columns(len(selected_specialists))
        for i, specialist in enumerate(selected_specialists.keys()):
            with specialist_cols[i]:
                st.info(f"**{specialist}**")

        if st.button("🚀 Start Medical Analysis", type="primary", use_container_width=True):
            with st.spinner("Running comprehensive medical analysis..."):
                try:
                    # Run analysis
                    specialist_responses, final_diagnosis = run_medical_analysis(
                        st.session_state.medical_report, st.session_state.patient_age, selected_specialists
                    )

                    # Display results
                    st.success("✅ Analysis completed!")

                    # Specialist Reports
                    st.subheader("📋 Individual Specialist Reports")

                    for specialist, response in specialist_responses.items():
                        with st.expander(f"📄 {specialist} Report", expanded=False):
                            st.markdown(response)

                    # Final Diagnosis
                    st.subheader("🎯 Final Multidisciplinary Assessment")
                    st.markdown("---")
                    st.markdown(final_diagnosis)

                    # Save results
                    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                    results_dir = "results"
                    os.makedirs(results_dir, exist_ok=True)

                    # Save detailed report
                    report_file = f"{results_dir}/medical_analysis_{timestamp}.txt"
                    with open(report_file, "w") as f:
                        f.write(f"MEDICAL ANALYSIS REPORT\n")
                        f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                        f.write(f"Patient: {st.session_state.patient_name or 'Not specified'}\n")
                        f.write(f"Age: {st.session_state.patient_age}\n")
                        f.write(f"Category: {age_category}\n\n")
                        f.write(f"ORIGINAL REPORT:\n{st.session_state.medical_report}\n\n")
                        f.write("SPECIALIST REPORTS:\n")
                        f.write("="*50 + "\n")
                        for specialist, response in specialist_responses.items():
                            f.write(f"\n{specialist.upper()}:\n")
                            f.write("-" * 30 + "\n")
                            f.write(f"{response}\n\n")
                        f.write("\nFINAL DIAGNOSIS:\n")
                        f.write("="*50 + "\n")
                        f.write(final_diagnosis)

                    st.success(f"📁 Full report saved to: {report_file}")

                    # Download button
                    with open(report_file, "r") as f:
                        st.download_button(
                            label="📥 Download Full Report",
                            data=f.read(),
                            file_name=f"medical_analysis_{st.session_state.patient_name or 'patient'}_{timestamp}.txt",
                            mime="text/plain"
                        )

                except Exception as e:
                    st.error(f"❌ Error during analysis: {str(e)}")

    # Footer
    st.divider()
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>🏥 AI Medical Diagnostics Assistant | Advanced Healthcare Analysis with Speech Recognition</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
