def generate_report(findings):
    report = []
    report.append("IAM Least Privilege Analysis Report")
    report.append("-" * 40)

    for category, items in findings.items():
        report.append(f"n{category.replace('_', ' ').title()}:")
        if not items:
            report.append(" None Detected")
        else:
            for item in set(items):
                report.append(f"   {item}")
    
    return "\n".join(report)