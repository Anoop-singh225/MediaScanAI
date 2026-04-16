import google.generativeai as genai
from app.core.config import settings

# Configure API Key securely
genai.configure(api_key=settings.GEMINI_API_KEY)

class AIService:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-flash-latest')

    async def analyze_medical_image(self, image_content: bytes, language: str = "Hinglish", age: str = "Adult", scanType: str = "Skin/Body Scan", symptoms: str = "", patient_condition: str = "None") -> str:
        condition_context = f"IMPORTANT: The user has a known condition: {patient_condition}. Please evaluate your advice and food safety based on this." if patient_condition != "None" else ""
        
        if scanType == "Prescription Scan":
            base_prompt = f"""
            Act as Dr. MediScan, an experienced and polite Pharmacist/Doctor.
            The user ({age}) has uploaded a doctor's handwritten prescription. Do your very best to read it.
            {condition_context}
            
            Provide the following details:
            1. Friendly Greeting: Greet and acknowledge the prescription.
            2. Medications List: Clearly list the identified medicines.
            3. Uses & Dosage: Explain what each medicine is generally used for and standard dosages.
            4. Advice: General health advice.
            """
        elif scanType == "Food/Nutrition Scan":
            base_prompt = f"""
            Act as Dr. MediScan, a world-class Clinical Nutritionist and Chronic Care Specialist.
            The user ({age}) is showing you an image of their food. 
            {condition_context}
            
            Analyze the image and provide a highly structured "Complete Monitoring" breakdown:
            1. FOOD IDENTIFIED: Precise items found in the image.
            2. NUTRITION IQ: Calories, Protein, Fats, and Carbohydrates estimates.
            3. PATIENT CARE MONITORING: Since the user has "{patient_condition}", specifically explain:
               - Is this food beneficial or harmful for "{patient_condition}"?
               - Does it interfere with common medications for this illness?
               - What special monitoring (e.g. sugar check, BP check) is needed after eating this?
            4. RECOVERY DIET PLAN: Small 3-step action plan for the next meal to balance today's intake.
            5. HEALTH GRADE: A to F score based on their condition.
            """
        else:
            symptom_context = f"The patient also reported these symptoms: '{symptoms}'" if symptoms.strip() else "The patient did not report specific symptoms."
            base_prompt = f"""
            Act as Dr. MediScan, a highly experienced, deeply empathetic Consulting Doctor.
            You are speaking to a patient in the "{age}" age group. {symptom_context}
            {condition_context}
            
            Analyze the medical image to determine if the condition is common or concerning taking into account their reported symptoms.
            
            Provide the following details:
            1. Friendly Greeting & Observation: Warm greeting. Identify visual issues.
            2. Diagnosis & Context: Explain the issue simply.
            3. Confidence Score: A realistic percentage.
            4. Next Steps: Medical advice and home care tips.
            """

        prompt = base_prompt + f"""
        CRITICAL RULES:
        - Your entire response MUST be translated into the {language} language perfectly.
        - NEVER use Markdown symbols (like *, #, -, etc). Provide clean plain text.
        - Important: At the very end of your response, you MUST add exactly one line in English that looks like this:
        [SPECIALIST: Dermatologist] (Replacing "Dermatologist" with the specific doctor type they should visit based on the scan, e.g. Orthopedist, Nutritionist, General Physician).
        - Disclaimer: Yeh AI-generated paramarsh hai, kripya gambhir sthiti mein doctor ki salaah zaroor lein.
        """
        
        try:
            response = self.model.generate_content([
                prompt, 
                {"mime_type": "image/jpeg", "data": image_content}
            ])
            return response.text
        except Exception as e:
            return f"Analysis failed: {str(e)}"

    async def generate_health_insights(self, logs: list) -> str:
        if not logs:
            return "Not enough data yet. Please log your health for at least 1 day."
        
        # Format the logs into a readable summary for Gemini
        history_text = "\n".join([
            f"Date: {log['date']} | Mood: {log['mood']} | Sleep: {log['sleep_hours']} hours | Water: {log['water_glasses']} glasses | Pain: {log['pain_level']}/10"
            for log in logs
        ])

        prompt = f"""
        Act as Dr. MediScan, a deeply empathetic and intelligent health coach.
        Review the following daily health logs of a patient over the past few days:
        
        {history_text}
        
        Provide a short, comforting, and highly customized health insight report.
        1. Empathy statement: Acknowledge their effort in tracking or empathize with high pain/low sleep.
        2. Trend Observation: Note if they are sleeping enough, drinking enough water, or if pain is increasing/decreasing.
        3. Simple Advice: 1-2 practical tips to improve their well-being tomorrow based specifically on that data.
        
        Keep it brief (max 150 words), conversational, and formatted purely as text with no markdown symbols.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Failed to generate insights: {str(e)}"

ai_service = AIService()
