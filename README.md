# iam-least-privilege-analyzer
Python tool that analyzes AWS IAM policies to identify over-permissive access and least-privilege violations.
# IAM Least Privilege Analyzer

## Overview
This project analyzes AWS IAM policies to identify over-permissive access
that violates the principle of least privilege.

## Why This Matters
Overly broad IAM permissions are a leading cause of cloud security breaches.
This tool helps security engineers quickly identify risky permissions before
they reach production.

## Features
- Detects wildcard actions and resources
- Flags high-risk IAM permissions
- Parses real AWS IAM policy JSON
- Generates a human-readable security report

## Use Cases
- Cloud security audits
- IAM policy reviews
- Least privilege enforcement
- Security automation pipelines

## How It Works
1. Loads an IAM policy JSON file
2. Analyzes each statement
3. Identifies:
   - Wildcards
   - Over-permissioned actions
   - High-risk IAM operations
4. Outputs a security-focused report

## Future Improvements
- AWS API integration
- Auto-remediation suggestions
- Role trust policy analysis
- CI/CD integration

## Author
Built as a portfolio project to demonstrate applied cloud security engineering skills.