import sys
import os

# Setup python path to import backend
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.ai.resume_parser import ResumeParserModule

def test_regex_extractions():
    parser = ResumeParserModule()
    
    # Test Email
    email = parser._extract_email("Resume content contact@example.com more text")
    assert email == "contact@example.com"
    
    # Test Phone
    phone = parser._extract_phone("My phone number is 123-456-7890 please call")
    assert phone == "123-456-7890"
    
    # Test Name extraction from email prefix
    name_info = parser._extract_name("", "john.doe@example.com")
    assert name_info["first_name"] == "John"
    assert name_info["last_name"] == "Doe"
    
    # Test skills extraction
    skills = parser._extract_skills("Experienced in python and fastapi backend services.")
    assert "python" in skills
    assert "fastapi" in skills

    print("Resume parser extraction tests passed successfully!")

if __name__ == "__main__":
    test_regex_extractions()
