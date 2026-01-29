from analyzer.policy_loader import load_policy
from analyzer.policy_analyzer import analyze_policy
from analyzer.report import generate_report
import sys

def main():
    if len(sys.argv) !=2:
        print("Usage: python main.py <policy_file.json>")
        sys.exit
    
    policy_file = sys.argv[1]

    try:
        policy = load_policy(policy_file)
        findings = analyze_policy(policy)
        report = generate_report(findings)
        print(report)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()