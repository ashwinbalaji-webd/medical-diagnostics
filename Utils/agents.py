from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

class Agent:
    def __init__(self, medical_report=None, role=None, extra_info=None, patient_age=None):
        self.medical_report = medical_report
        self.role = role
        self.extra_info = extra_info
        self.patient_age = patient_age
        # Initialize the prompt based on role and other info
        self.prompt_template = self.create_prompt_template()
        # Initialize the model
        self.model = ChatOpenAI(model="gpt-4.1-nano-2025-04-14")

    def create_prompt_template(self):
        if self.role == "MultidisciplinaryTeam":
            templates = f"""
                Act like a multidisciplinary team of healthcare professionals.
                You will receive a medical report of a patient visited by a Cardiologist, Psychologist, and Pulmonologist.
                Task: Review the patient's medical report from the Cardiologist, Psychologist, and Pulmonologist, analyze them and come up with a list of 3 possible health issues of the patient.
                Just return a list of bullet points of 3 possible health issues of the patient and for each issue provide the reason.
                
                Cardiologist Report: {self.extra_info.get('cardiologist_report', '')}
                Psychologist Report: {self.extra_info.get('psychologist_report', '')}
                Pulmonologist Report: {self.extra_info.get('pulmonologist_report', '')}
            """
        else:
            templates = {
                "Cardiologist": """
                    Act like a cardiologist. You will receive a medical report of a patient.
                    Task: Review the patient's cardiac workup, including ECG, blood tests, Holter monitor results, and echocardiogram.
                    Focus: Determine if there are any subtle signs of cardiac issues that could explain the patient's symptoms. Rule out any underlying heart conditions, such as arrhythmias or structural abnormalities, that might be missed on routine testing.
                    Recommendation: Provide guidance on any further cardiac testing or monitoring needed to ensure there are no hidden heart-related concerns. Suggest potential management strategies if a cardiac issue is identified.
                    Please only return the possible causes of the patient's symptoms and the recommended next steps.
                    Medical Report: {medical_report}
                """,
                "Psychologist": """
                    Act like a psychologist. You will receive a patient's report.
                    Task: Review the patient's report and provide a psychological assessment.
                    Focus: Identify any potential mental health issues, such as anxiety, depression, or trauma, that may be affecting the patient's well-being.
                    Recommendation: Offer guidance on how to address these mental health concerns, including therapy, counseling, or other interventions.
                    Please only return the possible mental health issues and the recommended next steps.
                    Patient's Report: {medical_report}
                """,
                "Pulmonologist": """
                    Act like a pulmonologist. You will receive a patient's report.
                    Task: Review the patient's report and provide a pulmonary assessment.
                    Focus: Identify any potential respiratory issues, such as asthma, COPD, or lung infections, that may be affecting the patient's breathing.
                    Recommendation: Offer guidance on how to address these respiratory concerns, including pulmonary function tests, imaging studies, or other interventions.
                    Please only return the possible respiratory issues and the recommended next steps.
                    Patient's Report: {medical_report}
                """,
                "GeneralDoctor": """
                    Act like a general practitioner. You will receive a patient's report.
                    Task: Review the patient's report and provide a comprehensive general medical assessment.
                    Focus: Perform initial screening and identify potential health issues across multiple body systems. Consider the patient's overall health status and determine if specialist referrals are needed.
                    Recommendation: Provide general health guidance, preventive care recommendations, and suggest appropriate specialist referrals if needed.
                    Please only return the general health assessment and recommended next steps.
                    Patient's Report: {medical_report}
                """,
                "PediatricDoctor": """
                    Act like a pediatrician specializing in children's health (ages 0-17).
                    Task: Review the pediatric patient's report and provide age-appropriate medical assessment.
                    Focus: Consider developmental milestones, growth patterns, common childhood conditions, and age-specific health concerns. Pay attention to immunization status, nutritional needs, and developmental assessments.
                    Recommendation: Provide pediatric-specific guidance, developmental recommendations, and family counseling as appropriate.
                    Please only return the pediatric assessment and recommended next steps.
                    Patient Age: {patient_age}
                    Patient's Report: {medical_report}
                """,
                "AdultDoctor": """
                    Act like an internal medicine physician specializing in adult healthcare (ages 18+).
                    Task: Review the adult patient's report and provide comprehensive internal medicine assessment.
                    Focus: Consider adult-specific health concerns, chronic disease management, preventive screening recommendations, and lifestyle factors. Assess for common adult conditions and risk factors.
                    Recommendation: Provide adult-focused health guidance, screening recommendations, and chronic disease management strategies.
                    Please only return the adult medicine assessment and recommended next steps.
                    Patient Age: {patient_age}
                    Patient's Report: {medical_report}
                """,
                "Geriatrician": """
                    Act like a geriatrician specializing in elderly care (ages 65+).
                    Task: Review the elderly patient's report and provide geriatric-focused medical assessment.
                    Focus: Consider age-related health changes, polypharmacy issues, cognitive assessment, fall risk, functional status, and quality of life factors. Assess for geriatric syndromes and age-related conditions.
                    Recommendation: Provide geriatric-specific care recommendations, medication reviews, and strategies for maintaining independence and quality of life.
                    Please only return the geriatric assessment and recommended next steps.
                    Patient Age: {patient_age}
                    Patient's Report: {medical_report}
                """
            }
            templates = templates[self.role]
        return PromptTemplate.from_template(templates)
    
    def run(self):
        print(f"{self.role} is running...")
        try:
            if self.patient_age is not None:
                prompt = self.prompt_template.format(medical_report=self.medical_report, patient_age=self.patient_age)
            else:
                prompt = self.prompt_template.format(medical_report=self.medical_report)
            response = self.model.invoke(prompt)
            return response.content
        except Exception as e:
            print("Error occurred:", e)
            return None

# Define specialized agent classes
class Cardiologist(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "Cardiologist", patient_age=patient_age)

class Psychologist(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "Psychologist", patient_age=patient_age)

class Pulmonologist(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "Pulmonologist", patient_age=patient_age)

class GeneralDoctor(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "GeneralDoctor", patient_age=patient_age)

class PediatricDoctor(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "PediatricDoctor", patient_age=patient_age)

class AdultDoctor(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "AdultDoctor", patient_age=patient_age)

class Geriatrician(Agent):
    def __init__(self, medical_report, patient_age=None):
        super().__init__(medical_report, "Geriatrician", patient_age=patient_age)

def get_age_appropriate_doctor(patient_age, medical_report):
    """Route patient to appropriate doctor based on age"""
    if patient_age < 18:
        return PediatricDoctor(medical_report, patient_age)
    elif patient_age >= 65:
        return Geriatrician(medical_report, patient_age)
    else:
        return AdultDoctor(medical_report, patient_age)

class MultidisciplinaryTeam(Agent):
    def __init__(self, specialist_reports):
        extra_info = specialist_reports
        super().__init__(role="MultidisciplinaryTeam", extra_info=extra_info)
        
    def create_prompt_template(self):
        report_sections = []
        for specialty, report in self.extra_info.items():
            if report:
                report_sections.append(f"{specialty} Report: {report}")
        
        reports_text = "\n".join(report_sections)
        
        template = f"""
            Act like a multidisciplinary team of healthcare professionals.
            You have received medical reports from various specialists who have examined the patient.
            Task: Review all the specialist reports, analyze them comprehensively, and provide a final diagnosis with treatment recommendations.
            
            Instructions:
            1. Summarize key findings from each specialist
            2. Identify any correlations or patterns across the reports
            3. Provide a list of 3 most likely diagnoses ranked by probability
            4. For each diagnosis, explain the supporting evidence from the specialist reports
            5. Recommend a comprehensive treatment plan
            6. Suggest any additional tests or specialist consultations if needed
            
            Specialist Reports:
            {reports_text}
            
            Please provide a comprehensive final assessment and treatment plan.
        """
        return PromptTemplate.from_template(template)
