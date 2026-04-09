import json
from .schemas import Finding

class NLPModule:
    def __init__(self):
        pass

    def analyze_lab_results(self, lab_text: str, patient_id: str) -> dict:
        """
        MOCK: Parses a given lab text string (list format) and correlates it with findings.
        Returns a dict with impression and recommendations.
        """
        impression = ""
        abnormal_tests = []
        try:
            # Parse line by line or comma-separated
            lines = [line.strip() for line in lab_text.replace(",", "\n").split("\n") if line.strip()]
            for item in lines:
                if "high" in item.lower() or "low" in item.lower() or "abnormal" in item.lower() or "critical" in item.lower():
                    abnormal_tests.append(item)
                    
            if abnormal_tests:
                impression = f"Abnormal lab results detected: {'; '.join(abnormal_tests)}. Clinical correlation required."
            else:
                impression = "Lab results are within normal limits."
        except Exception as e:
            impression = "Could not parse lab results."
            
        return {
            "impression": impression,
            "recommendations": "Recommend routine follow-up." if not abnormal_tests else "Recommend follow-up testing and clinical correlation."
        }
        
    def generate_impression_and_recommendations(self, findings: list[Finding], lab_analysis: dict = None) -> tuple[str, str]:
        """
        Synthesizes findings into an impression and recommendation using NLP.
        """
        # Mock logic
        has_abnormal = any(f.severity != "Normal" for f in findings)
        
        impression_parts = []
        rec_parts = []
        
        if has_abnormal:
            impression_parts.append("Abnormal findings detected on imaging.")
            rec_parts.append("Consider specialist consultation based on specific abnormalities.")
        else:
            impression_parts.append("No acute abnormalities detected on imaging.")
            rec_parts.append("No immediate imaging follow-up required.")
            
        if lab_analysis:
            if lab_analysis.get("impression"):
               impression_parts.append(lab_analysis["impression"]) 
            if lab_analysis.get("recommendations"):
               rec_parts.append(lab_analysis["recommendations"])
               
        impression = " ".join(impression_parts)
        recommendations = " ".join(rec_parts)
        
        return impression, recommendations
