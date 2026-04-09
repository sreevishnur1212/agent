from .schemas import MedicalReport
from .vision import VisionModule
from .nlp import NLPModule

class MedicalReportAgent:
    def __init__(self):
        self.vision = VisionModule()
        self.nlp = NLPModule()
        
    def analyze_full_case(self, image_path: str, modality: str, patient_id: str, lab_data: str = None) -> MedicalReport:
        """
        Orchestrates the vision and NLP modules to generate a complete report.
        """
        # 1. Vision: Analyze imaging
        findings = self.vision.analyze_image(image_path, modality)
        
        # 2. NLP: Analyze labs
        lab_analysis = None
        if lab_data:
            lab_analysis = self.nlp.analyze_lab_results(lab_data, patient_id)
            
        # 3. NLP: Generate overall impression & recommendations
        impression, recommendations = self.nlp.generate_impression_and_recommendations(findings, lab_analysis)
        
        # 4. Construct Final Report
        report = MedicalReport(
            patient_id=patient_id,
            modality=modality,
            findings=findings,
            impression=impression,
            recommendations=recommendations,
            requires_review=any(f.requires_review for f in findings)
        )
        
        return report
