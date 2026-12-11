import time
import json

# Sample benchmark harness comparing schema adherence & latency across models
TEST_PROMPT = """
Extract structured research metadata from raw text into strict JSON:
Fields: title (str), sample_size (int), primary_finding (str), confidence_score (float 0-1).
"""

def validate_schema(raw_response: str) -> dict:
    """Validates strict JSON schema compliance for data-to-document pipelines."""
    start = time.time()
    try:
        data = json.loads(raw_response)
        required = {"title", "sample_size", "primary_finding", "confidence_score"}
        has_keys = required.issubset(data.keys())
        valid_types = (
            isinstance(data.get("title"), str)
            and isinstance(data.get("sample_size"), int)
            and isinstance(data.get("primary_finding"), str)
            and isinstance(data.get("confidence_score"), (int, float))
        )
        is_valid = has_keys and valid_types
    except json.JSONDecodeError:
        is_valid = False

    elapsed_ms = round((time.time() - start) * 1000, 3)
    return {"valid": is_valid, "validation_ms": elapsed_ms}

if __name__ == "__main__":
    sample_output = '{"title": "EV Adoption Study", "sample_size": 1250, "primary_finding": "68% cost reduction", "confidence_score": 0.94}'
    result = validate_schema(sample_output)
    print(f"Schema Valid: {result['valid']} | Validation Time: {result['validation_ms']}ms")
