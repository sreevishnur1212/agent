import json
import argparse
from src.orchestrator import MedicalReportAgent
from src.oversight import OversightModule

def main():
    parser = argparse.ArgumentParser(description="Medical Reporting CLI")
    parser.add_argument("--image", type=str, default="data/sample_xray.png", help="Path to image")
    parser.add_argument("--modality", type=str, default="X-RAY", help="Modality (e.g., X-RAY, MRI)")
    parser.add_argument("--patient_id", type=str, default="PT-10293", help="Patient ID")
    parser.add_argument("--labs", type=str, default="data/sample_labs.json", help="Path to lab JSON")
    args = parser.parse_args()

    print("\n" + "="*60)
    print("⚠️ PROTOTYPE MEDICAL DISCLAIMER ⚠️")
    print("THIS IS A NON-CLINICAL PROTOTYPE FOR HACKATHON DEMONSTRATION ONLY.")
    print("DO NOT USE FOR CLINICAL DECISION MAKING.")
    print("="*60 + "\n")

    # Load Labs
    lab_json = None
    try:
        with open(args.labs, "r") as f:
            lab_json = f.read()
    except FileNotFoundError:
        print(f"Warning: Lab file {args.labs} not found. Proceeding without labs.")
        
    # Orchestrate
    agent = MedicalReportAgent()
    print("Analyzing image and labs...")
    report = agent.analyze_full_case(
        image_path=args.image,
        modality=args.modality,
        patient_id=args.patient_id,
        lab_json=lab_json
    )
    
    print("\n--- Auto-Generated Report ---")
    print(report.to_markdown())
    
    # Mock Review
    oversight = OversightModule()
    print("\nSimulating Radiologist Review...")
    report = oversight.submit_review(
        report=report,
        status="Approved",
        reviewer="Dr. Jane Doe, MD",
        comments="Findings correlate with patient history. Agree with AI assessment."
    )
    
    print("\n--- Final Report (After Review) ---")
    print(report.to_markdown())

if __name__ == "__main__":
    main()
