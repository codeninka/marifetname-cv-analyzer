import pytest
import numpy as np
from src.face_analyzer import FaceAnalyzer
from src.marifetname_rules import MarifetnameRuleEngine

def test_distance_calculation():
    """Öklid mesafesi hesaplama fonksiyonunu doğrular."""
    p1 = np.array([0, 0, 0])
    p2 = np.array([3, 4, 0])
    # 3-4-5 üçgeni
    assert FaceAnalyzer._calculate_distance(p1, p2) == pytest.approx(5.0)

def test_rule_engine_normal_ratios():
    """Tüm oranlar dengeli (normal) olduğunda kural motorunun davranışını test eder."""
    engine = MarifetnameRuleEngine()
    
    # Ortalama/mutedil insan yüzü oranları
    normal_ratios = {
        "forehead_ratio": 0.32,
        "eye_size_ratio": 0.20,
        "eye_distance_ratio": 0.21,
        "nose_length_ratio": 0.23,
        "nose_width_ratio": 0.25,
        "lip_thickness_ratio": 0.06,
        "chin_ratio": 0.10,
        "jaw_width_ratio": 0.50,
        "face_shape_index": 1.28,
        "eyebrow_distance_ratio": 0.12,
        "eyebrow_arch_ratio": 0.10
    }
    
    analysis = engine.analyze_ratios(normal_ratios)
    
    assert "evaluations" in analysis
    assert "temperament_scores" in analysis
    assert "dominant_temperament" in analysis
    assert "temperament_explanation" in analysis
    
    # Tüm temel özelliklerin "Normal" durumunda olduğunu doğrula
    evals = analysis["evaluations"]
    for key, info in evals.items():
        if key not in ["skin_tone", "eye_color", "forehead_wrinkles", "head_size"]:
            assert info["status"] == "Normal"

def test_rule_engine_extreme_ratios():
    """Uç oranlarda (Dar/Geniş vb.) kural motorunun doğru eşikleri tetiklediğini test eder."""
    engine = MarifetnameRuleEngine()
    
    # Geniş alın, küçük gözler, uzun burun, ince dudaklar içeren bir profil (Balgamî/Sevdavî karışımı)
    extreme_ratios = {
        "forehead_ratio": 0.40,        # Geniş (> 0.36)
        "eye_size_ratio": 0.15,        # Küçük (< 0.17)
        "eye_distance_ratio": 0.26,    # Geniş (> 0.24)
        "nose_length_ratio": 0.28,    # Uzun (> 0.26)
        "nose_width_ratio": 0.20,     # Dar (< 0.22)
        "lip_thickness_ratio": 0.03,   # İnce (< 0.04)
        "chin_ratio": 0.14,           # Uzun (> 0.12)
        "jaw_width_ratio": 0.40,       # Dar (< 0.45)
        "face_shape_index": 1.45,      # Uzun (> 1.35)
        "eyebrow_distance_ratio": 0.17 # Geniş (> 0.15)
    }
    
    analysis = engine.analyze_ratios(extreme_ratios)
    evals = analysis["evaluations"]
    
    assert evals["forehead"]["status"] == "Geniş"
    assert evals["eye_size"]["status"] == "Küçük"
    assert evals["eye_distance"]["status"] == "Geniş"
    assert evals["nose_length"]["status"] == "Uzun"
    assert evals["nose_width"]["status"] == "Dar"
    assert evals["lip_thickness"]["status"] == "İnce"
    assert evals["chin"]["status"] == "Uzun"
    assert evals["jaw_width"]["status"] == "Dar"
    assert evals["face_shape"]["status"] == "Uzun"
    assert evals["eyebrow_distance"]["status"] == "Geniş"
    
    # Dominant mizaç hesaplandığını doğrula
    assert analysis["dominant_temperament"] is not None
