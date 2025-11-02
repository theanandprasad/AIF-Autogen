"""
Unit Test for Document Extractor
Tests data extraction from Form A documents
"""

import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from document_extractor import DocumentExtractor


def test_extraction():
    """Test extraction with sample Form A document"""
    print("=" * 60)
    print("Testing Document Extractor")
    print("=" * 60)
    
    # Path to sample document
    sample_path = 'docs/Sigma Finstock Trust_Draft Form A_v4_17.01.25.docx'
    
    if not os.path.exists(sample_path):
        print(f"❌ Sample file not found: {sample_path}")
        print("Please ensure the sample Form A document is in the docs/ folder")
        return False
    
    print(f"\n📄 Loading document: {sample_path}")
    
    try:
        # Create extractor
        extractor = DocumentExtractor(sample_path)
        print("✓ Document loaded successfully")
        
        # Extract data
        print("\n🔍 Extracting data...")
        data = extractor.extract_data()
        
        # Display results
        print("\n" + "=" * 60)
        print("EXTRACTION RESULTS")
        print("=" * 60)
        
        fields = [
            ('Trust Name', 'trust_name'),
            ('Trustee Company', 'trustee_company'),
            ('Trustee Address', 'trustee_address'),
            ('Contact Person', 'contact_person'),
            ('Phone Number', 'phone_number'),
            ('Email', 'email')
        ]
        
        found_count = 0
        for label, key in fields:
            value = data.get(key)
            if value:
                found_count += 1
                # Truncate long values for display
                display_value = value if len(value) <= 60 else value[:57] + "..."
                print(f"✓ {label:20} : {display_value}")
            else:
                print(f"✗ {label:20} : Not found")
        
        print("\n" + "=" * 60)
        print(f"Summary: {found_count}/6 fields extracted successfully")
        print("=" * 60)
        
        # Validation
        if found_count >= 4:
            print("\n✅ TEST PASSED: Extraction working correctly")
            return True
        else:
            print("\n⚠️  TEST WARNING: Less than 4 fields extracted")
            print("This may indicate issues with the document structure")
            return False
    
    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    print("\n🧪 Running Document Extractor Test\n")
    success = test_extraction()
    print("\n" + "=" * 60)
    if success:
        print("✅ All tests completed successfully!")
    else:
        print("❌ Tests failed - please review the output above")
    print("=" * 60 + "\n")
    sys.exit(0 if success else 1)

