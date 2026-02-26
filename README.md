# 🏥 AI Medical Diagnostics Assistant

An advanced medical diagnostics system that combines speech-to-text functionality with AI-powered medical analysis. The system features age-based doctor routing and a comprehensive Streamlit interface for an interactive medical consultation experience.

## 🌟 Features

### 🎙️ Speech-to-Text Integration
- **Real-time Audio Recording**: Record medical reports directly through the web interface
- **Audio File Upload**: Support for MP3, WAV, M4A, and MP4 formats
- **OpenAI Whisper Integration**: High-accuracy speech transcription
- **Manual Text Input**: Option to type medical reports directly

### 👩‍⚕️ Age-Based Medical Routing
- **Pediatric Care (0-17 years)**: Specialized pediatrician consultation
- **Adult Medicine (18-64 years)**: Internal medicine specialist
- **Geriatric Care (65+ years)**: Geriatrician with elderly care expertise
- **General Practice**: General practitioner for comprehensive care

### 🩺 Multi-Specialist Analysis
- **Cardiologist**: Heart and cardiovascular system analysis
- **Psychologist**: Mental health and psychological assessment
- **Pulmonologist**: Respiratory system evaluation
- **General Doctor**: Comprehensive health screening
- **Age-Appropriate Specialists**: Automatic routing based on patient age

### 🤖 AI-Powered Diagnostics
- **Concurrent Analysis**: Multiple specialists analyze simultaneously
- **Multidisciplinary Team Assessment**: Final diagnosis from team consultation
- **Evidence-Based Recommendations**: Treatment plans with supporting evidence
- **Comprehensive Reports**: Detailed analysis with downloadable reports

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Required Python packages (see requirements.txt)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd AI-Agents-for-Medical-Diagnostics-main
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   - Create or update `apikey.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the Streamlit application**:
   ```bash
   streamlit run streamlit_app.py
   ```

5. **Access the application**:
   - Open your browser and go to `http://localhost:8501`

## 📋 Usage Guide

### 1. Patient Information Setup
- Enter patient name and age in the sidebar
- The system automatically determines the appropriate primary care physician based on age:
  - **0-17 years**: Pediatrician
  - **18-64 years**: Internal Medicine Doctor
  - **65+ years**: Geriatrician

### 2. Select Additional Specialists
Choose from available specialists based on symptoms:
- ✅ Cardiologist (heart conditions)
- ✅ Psychologist (mental health)
- ✅ Pulmonologist (respiratory issues)
- ✅ General Doctor (comprehensive care)

### 3. Input Medical Information
Choose one of three methods:

#### 🎙️ Record Audio
- Click the microphone button to start recording
- Speak clearly about symptoms, medical history, and concerns
- Click "Transcribe Recording" to convert speech to text
- Edit the transcription if needed

#### 📁 Upload Audio File
- Upload audio files in MP3, WAV, M4A, or MP4 format
- Click "Transcribe Upload" to process the file
- Review and edit the transcription

#### ⌨️ Type Report
- Directly type your medical report
- Include symptoms, medical history, current medications, and concerns

### 4. Medical Analysis
- Review the selected medical team
- Click "Start Medical Analysis" to begin the diagnostic process
- The system runs multiple specialists concurrently for faster results
- View individual specialist reports and final team assessment

### 5. Results and Reports
- Access individual specialist assessments
- Review the comprehensive multidisciplinary diagnosis
- Download the complete medical analysis report
- Reports are automatically saved with timestamps

## 🏗️ System Architecture

### Core Components

#### `streamlit_app.py`
- Main Streamlit application
- User interface and interaction handling
- Audio processing and transcription
- Results display and file management

#### `Utils/agents.py`
- Medical specialist AI agents
- Age-based routing logic
- Multidisciplinary team coordination
- Prompt templates for different specialties

#### `main.py` (Legacy)
- Original command-line interface
- File-based medical report processing
- Concurrent agent execution

### AI Agent Classes

#### Base Agent Class
```python
class Agent:
    def __init__(self, medical_report=None, role=None, extra_info=None, patient_age=None)
    def create_prompt_template(self)
    def run(self)
```

#### Specialist Agents
- `Cardiologist`: Heart and cardiovascular analysis
- `Psychologist`: Mental health assessment
- `Pulmonologist`: Respiratory system evaluation
- `GeneralDoctor`: Comprehensive medical screening
- `PediatricDoctor`: Pediatric care (0-17 years)
- `AdultDoctor`: Adult medicine (18-64 years)
- `Geriatrician`: Geriatric care (65+ years)

#### Team Coordination
- `MultidisciplinaryTeam`: Synthesizes all specialist reports
- `get_age_appropriate_doctor()`: Routes patients based on age

## 🔧 Configuration

### Model Configuration
The system uses OpenAI's GPT-4 model for medical analysis:
```python
self.model = ChatOpenAI(model="gpt-4.1-nano-2025-04-14")
```

### Audio Processing
Speech-to-text powered by OpenAI Whisper:
```python
transcript = openai.Audio.transcribe("whisper-1", audio_file)
```

### File Management
- Audio files: Temporary storage with automatic cleanup
- Reports: Saved in `results/` directory with timestamps
- Format: Text files with comprehensive analysis

## 📊 Sample Output

### Individual Specialist Report
```
CARDIOLOGIST ASSESSMENT:
- Possible cardiac arrhythmia based on reported palpitations
- Recommend 24-hour Holter monitor
- Consider stress echocardiogram
- Follow-up in 2 weeks

PSYCHOLOGIST ASSESSMENT:
- Signs of anxiety disorder
- Recommend cognitive behavioral therapy
- Consider anxiety screening questionnaire
- Weekly therapy sessions initially
```

### Final Team Assessment
```
MULTIDISCIPLINARY TEAM DIAGNOSIS:

1. PRIMARY DIAGNOSIS (85% probability):
   Anxiety-induced cardiac symptoms
   - Supporting evidence from psychology report
   - Cardiac workup shows no structural abnormalities
   
2. SECONDARY DIAGNOSIS (10% probability):
   Mild cardiac arrhythmia with anxiety component
   
3. ALTERNATIVE DIAGNOSIS (5% probability):
   Thyroid dysfunction causing both symptoms

TREATMENT PLAN:
- Initiate anxiety management therapy
- Complete cardiac monitoring as precaution
- Thyroid function tests
- Follow-up in 4 weeks
```

## ⚠️ Important Disclaimers

### Medical Disclaimer
- **Educational Purpose Only**: This tool is designed for educational and demonstration purposes
- **Not a Medical Device**: Not intended for actual medical diagnosis or treatment
- **Professional Consultation Required**: Always consult qualified healthcare professionals
- **Emergency Situations**: For medical emergencies, contact emergency services immediately

### AI Limitations
- AI responses are based on training data and may not reflect current medical knowledge
- System cannot replace clinical examination and diagnostic tests
- Results should be interpreted by qualified medical professionals
- Individual cases may require specialized expertise not covered by the system

## 🔒 Privacy and Security

### Data Handling
- Audio files are temporarily stored and automatically deleted after processing
- Medical reports are saved locally only
- No data is transmitted to third parties except OpenAI for processing
- Users should not include personally identifiable information

### API Security
- Store API keys securely in environment files
- Never commit API keys to version control
- Use environment variables for production deployments

## 🛠️ Development

### Project Structure
```
AI-Agents-for-Medical-Diagnostics-main/
├── streamlit_app.py          # Main Streamlit application
├── main.py                   # Legacy CLI application
├── requirements.txt          # Python dependencies
├── apikey.env               # OpenAI API key (not in repo)
├── README.md                # This documentation
├── Utils/
│   └── agents.py            # AI medical agents
├── Medical Reports/         # Sample medical reports
├── results/                 # Generated analysis reports
└── audio_*                  # Temporary audio files (auto-cleanup)
```

### Adding New Specialists
1. Create new agent class in `Utils/agents.py`
2. Add prompt template for the specialty
3. Update specialist selection in `streamlit_app.py`
4. Test with sample medical reports

### Customizing Age Routing
Modify the `get_age_appropriate_doctor()` function to adjust age brackets:
```python
def get_age_appropriate_doctor(patient_age, medical_report):
    if patient_age < 16:  # Adjust pediatric age limit
        return PediatricDoctor(medical_report, patient_age)
    elif patient_age >= 60:  # Adjust geriatric age limit
        return Geriatrician(medical_report, patient_age)
    else:
        return AdultDoctor(medical_report, patient_age)
```

## 🤝 Contributing

### Contribution Guidelines
1. Fork the repository
2. Create a feature branch
3. Implement changes with proper testing
4. Update documentation as needed
5. Submit a pull request

### Areas for Enhancement
- Additional medical specialties (dermatology, orthopedics, etc.)
- Multi-language support for transcription
- Integration with medical databases
- Advanced symptom analysis algorithms
- Mobile-responsive interface improvements

## 📝 License

This project is for educational purposes. Please ensure compliance with relevant medical software regulations in your jurisdiction.

## 🆘 Support

### Common Issues
- **Transcription Errors**: Ensure clear audio quality and minimal background noise
- **API Errors**: Verify OpenAI API key is valid and has sufficient credits
- **Specialist Selection**: Age-appropriate doctors are automatically included
- **File Processing**: Large audio files may take longer to process

### Troubleshooting
1. Check API key configuration in `apikey.env`
2. Verify all dependencies are installed correctly
3. Ensure sufficient disk space for temporary audio files
4. Check internet connection for OpenAI API access

### Contact
For technical issues or questions about the implementation, please refer to the project documentation or create an issue in the repository.

---

**Remember**: This is an educational tool. Always consult qualified healthcare professionals for medical advice and diagnosis.
