"""
Unit Test for Document Generator
Tests document generation with template
"""

import sys
import os
from datetime import datetime

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from document_generator import DocumentGenerator


def test_generation():
    """Test document generation with sample data"""
    print("=" * 60)
    print("Testing Document Generator")
    print("=" * 60)
    
    # Paths
    template_path = 'docs/Annex A - Trustee Undertaking - Form A.docx'
    output_dir = 'outputs'
    
    # Check template exists
    if not os.path.exists(template_path):
        print(f"❌ Template not found: {template_path}")
        print("Please ensure the Annex A template is in the docs/ folder")
        return False
    
    print(f"\n📄 Template: {template_path}")
    print(f"📁 Output directory: {output_dir}")
    
    # Test data
    test_data = {
        "trust_name": "Test Investment Trust",
        "place": "Mumbai",
        "date": datetime.now().strftime('%d-%m-%Y'),
        "signatory_name": "John Doe",
        "designation": "Authorized Signatory",
        "contact_no": "+91 9876543210",
        "email_id": "test@example.com"
    }
    
    print("\n📝 Test Data:")
    for key, value in test_data.items():
        print(f"   {key:20} : {value}")
    
    try:
        # Create generator
        print("\n🔧 Initializing generator...")
        generator = DocumentGenerator(template_path, output_dir)
        print("✓ Generator initialized")
        
        # Generate document
        print("\n📄 Generating document...")
        output_file = generator.generate(test_data)
        
        # Verify output
        if os.path.exists(output_file):
            file_size = os.path.getsize(output_file)
            print(f"✓ Document generated successfully")
            print(f"\n" + "=" * 60)
            print("GENERATION RESULTS")
            print("=" * 60)
            print(f"Output file    : {output_file}")
            print(f"File size      : {file_size:,} bytes")
            print(f"Location       : {os.path.abspath(output_file)}")
            print("=" * 60)
            
            print("\n✅ TEST PASSED: Document generation working correctly")
            print("\n💡 Next step: Open the generated document in Microsoft Word")
            print("   to verify that all placeholders have been replaced correctly")
            return True
        else:
            print(f"❌ Output file not created: {output_file}")
            return False
    
    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    print("\n🧪 Running Document Generator Test\n")
    success = test_generation()
    print("\n" + "=" * 60)
    if success:
        print("✅ All tests completed successfully!")
    else:
        print("❌ Tests failed - please review the output above")
    print("=" * 60 + "\n")
    sys.exit(0 if success else 1)

