#!/usr/bin/env python3
import os
import sys
import argparse
from src.face_analyzer import FaceAnalyzer
from src.marifetname_rules import MarifetnameRuleEngine
from src.report_formatter import ReportFormatter

def main():
    parser = argparse.ArgumentParser(
        description="Erzurumlu İbrahim Hakkı'nın Marifetname'sindeki İlm-i Sima (fizyonomi) kurallarına göre yüz analizi.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "image_path",
        help="Analiz edilecek insan yüzü fotoğrafının (JPEG/PNG) dosya yolu."
    )
    
    # Kullanıcı argüman girmeden çalıştırırsa yardım mesajını göster
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)
        
    args = parser.parse_args()
    
    # Dosya kontrolü
    if not os.path.exists(args.image_path):
        print(f"\033[91m[HATA] Belirtilen dosya bulunamadı: {args.image_path}\033[0m", file=sys.stderr)
        sys.exit(1)
        
    if not os.path.isfile(args.image_path):
        print(f"\033[91m[HATA] Belirtilen yol bir dosya değil: {args.image_path}\033[0m", file=sys.stderr)
        sys.exit(1)

    print("\033[94m🔍 Yüz tespiti ve landmark çıkarımı başlatılıyor...\033[0m")
    
    try:
        # Analizörleri başlat
        analyzer = FaceAnalyzer()
        rule_engine = MarifetnameRuleEngine()
        
        # Yüzü analiz et
        analysis_result = analyzer.analyze_face(args.image_path)
        
        if not analysis_result["success"]:
            print(f"\033[91m[HATA] Yüz analizi başarısız oldu: {analysis_result.get('error')}\033[0m", file=sys.stderr)
            sys.exit(1)
            
        # Geometrik oranları al
        ratios = analysis_result["ratios"]
        
        # Marifetname kuralları ile yorumla
        rules_result = rule_engine.analyze_ratios(ratios)
        
        # Raporlama için verileri birleştir
        report_data = {
            "success": True,
            "image_size": analysis_result["image_size"],
            "ratios": ratios,
            "analysis": {
                "evals": rules_result["evaluations"],
                "temperament_scores": rules_result["temperament_scores"],
                "dominant_temperament": rules_result["dominant_temperament"],
                "temperament_explanation": rules_result["temperament_explanation"]
            }
        }
        
        # Raporu formatla ve konsola bas
        formatted_report = ReportFormatter.format_report(report_data)
        print(formatted_report)
        
    except Exception as e:
        import traceback
        print(f"\033[91m[HATA] Uygulama çalışırken beklenmedik bir hata oluştu: {e}\033[0m", file=sys.stderr)
        print("\033[90mHata Detayı:\033[0m", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
