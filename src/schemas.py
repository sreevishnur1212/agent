from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Finding(BaseModel):
    description: str = Field(..., description="Description of the finding")
    location: str = Field(..., description="Anatomical location of the finding")
    confidence: float = Field(..., description="Confidence score from 0.0 to 1.0", ge=0.0, le=1.0)
    severity: str = Field(..., description="Severity: Normal, Low, Medium, High, Critical")
    requires_review: bool = Field(True, description="Flag indicating if this specific finding needs extra scrutiny")

class OversightReview(BaseModel):
    status: str = Field("Pending", description="Review status: Pending, Approved, Rejected, Revised")
    reviewer: Optional[str] = Field(None, description="Name of the reviewing radiologist")
    comments: Optional[str] = Field(None, description="Radiologist's comments on the findings")
    timestamp: Optional[datetime] = Field(None, description="When the review was submitted")

class MedicalReport(BaseModel):
    patient_id: str
    modality: str
    findings: List[Finding] = []
    impression: str = Field("", description="Short summary and likely diagnosis")
    recommendations: str = Field("", description="Recommendations for follow-up")
    requires_review: bool = Field(True, description="Does the overall report need review?")
    radiologist_review: OversightReview = Field(default_factory=OversightReview)
    
    def to_markdown(self) -> str:
        md = f"# Radiology Report\n\n"
        md += f"**Patient ID:** {self.patient_id}\n"
        md += f"**Modality:** {self.modality}\n\n"
        md += "## Findings\n"
        for i, f in enumerate(self.findings):
            md += f"{i+1}. **{f.location}** - {f.description} (Severity: {f.severity}, Confidence: {f.confidence:.2f})\n"
            if f.requires_review:
                md += f"   - *⚠️ Requires Review*\n"
        md += f"\n## Impression\n{self.impression}\n\n"
        md += f"## Recommendations\n{self.recommendations}\n\n"
        md += "## Radiologist Oversight\n"
        md += f"- Status: **{self.radiologist_review.status}**\n"
        if self.radiologist_review.reviewer:
            md += f"- Reviewer: {self.radiologist_review.reviewer}\n"
        if self.radiologist_review.comments:
            md += f"- Comments: {self.radiologist_review.comments}\n"
        if self.radiologist_review.timestamp:
            md += f"- Timestamp: {self.radiologist_review.timestamp.isoformat()}\n"
        return md
