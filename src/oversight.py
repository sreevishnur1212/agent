from datetime import datetime
from .schemas import MedicalReport, OversightReview

class OversightModule:
    def __init__(self):
        pass
        
    def submit_review(self, report: MedicalReport, status: str, reviewer: str, comments: str = None) -> MedicalReport:
        """
        Updates the report with a radiologist's review.
        """
        review = OversightReview(
            status=status,
            reviewer=reviewer,
            comments=comments,
            timestamp=datetime.now()
        )
        report.radiologist_review = review
        # If approved, it no longer requires review
        if status.upper() == "APPROVED":
            report.requires_review = False
            
        return report
