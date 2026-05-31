from typing import Dict, Any

class ReportFormatter:
    """
    Yüz analiz sonuçlarını terminalde son derece premium, estetik
    ve okunaklı bir Unicode rapora dönüştüren sınıf.
    Gelişmiş özellikleri (ten rengi, göz rengi vb.) içerir.
    """
    
    # ANSI Renk Kodları
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    
    @classmethod
    def format_report(cls, results: Dict[str, Any]) -> str:
        """Analiz sonuçlarını görsel bir terminal raporuna çevirir."""
        if not results.get("success", False):
            return f"\n{cls.RED}{cls.BOLD}[HATA] {results.get('error', 'Bilinmeyen bir hata oluştu.')}{cls.RESET}\n"
            
        ratios = results["ratios"]
        rules = results["analysis"]
        evals = rules["evals"]
        
        lines = []
        
        # 1. Ana Başlık Bloğu
        lines.append(f"\n{cls.HEADER}{cls.BOLD}╔═══════════════════════════════════════════════════════════════════════════╗")
        lines.append(f"║             ERZURUMLU İBRAHİM HAKKI HAZRETLERİ'NİN                        ║")
        lines.append(f"║           MARİFETNAME 'İLM-İ SİMA' (FİZYONOMİ) RAPORU                    ║")
        lines.append(f"╚═══════════════════════════════════════════════════════════════════════════╝{cls.RESET}")
        
        # 2. Görsel Detayları
        width, height = results.get("image_size", (0, 0))
        lines.append(f"\n{cls.BOLD}📊 GÖRSEL VE GEOMETRİ BİLGİLERİ:{cls.RESET}")
        lines.append(f" ├─ Çözünürlük: {cls.CYAN}{width}x{height} piksel{cls.RESET}")
        lines.append(f" └─ Yüz Ölçüsü: Yükseklik = {cls.CYAN}{ratios['face_height']:.2f}px{cls.RESET}, Genişlik = {cls.CYAN}{ratios['face_width']:.2f}px{cls.RESET}")
        
        # 3. Yüz Özellikleri Analiz Tablosu
        lines.append(f"\n{cls.BOLD}🔍 FİZYONOMİK UYARLAMALAR VE DETAYLAR:{cls.RESET}")
        lines.append(f"┌──────────────────────┬─────────┬──────────────┬──────────────────────────────────────────────────────────────┐")
        lines.append(f"│ Yüz Bölgesi          │ Ölçüm   │ Durum        │ Marifetname Karakter ve Mizaç Yorumu                         │")
        lines.append(f"├──────────────────────┼─────────┼──────────────┼──────────────────────────────────────────────────────────────┤")
        
        feature_labels = {
            "forehead": "Alın Yüksekliği",
            "forehead_wrinkles": "Alın Çizgileri",
            "eye_size": "Göz Büyüklüğü",
            "eye_color": "Göz Rengi",
            "eye_distance": "Göz Aralığı",
            "nose_length": "Burun Uzunluğu",
            "nose_width": "Burun Genişliği",
            "lip_thickness": "Dudak Kalınlığı",
            "chin": "Çene Uzunluğu",
            "jaw_width": "Çene Genişliği",
            "face_shape": "Yüz Şekli",
            "eyebrow_distance": "Kaş Aralığı",
            "skin_tone": "Yüz/Ten Rengi",
            "head_size": "Baş Büyüklüğü"
        }
        
        for key, label in feature_labels.items():
            if key in evals:
                info = evals[key]
                val = info["value"]
                status = info["status"]
                interpretation = info["interpretation"]
                
                # Nitel özellikler için ölçüm değeri yerine "-" bas
                if key in ["skin_tone", "eye_color", "forehead_wrinkles", "head_size"]:
                    val_str = "  -  "
                else:
                    val_str = f"{val:.3f}"
                
                # Durum hücresi renklendirme (sol hizalama için)
                clean_status = status.split("/")[0].strip() # Çok Çizgili / Kırışık -> Çok Çizgili
                if clean_status in ["Geniş", "Büyük", "Uzun", "Kalın", "Beyaz", "Elâ", "Çizgisiz"]:
                    status_str = f"{cls.GREEN}{status:<12}{cls.RESET}"
                elif clean_status in ["Dar", "Küçük", "Kısa", "İnce", "Esmer", "Mavi", "Çok Çizgili", "Sarımtırak"]:
                    status_str = f"{cls.RED}{status:<12}{cls.RESET}"
                else:
                    status_str = f"{cls.BLUE}{status:<12}{cls.RESET}"
                    
                # Yorum metnini 60 karakter genişliğinde satırlara böl
                wrapped_interpretations = cls._wrap_text(interpretation, 60)
                
                for idx, text in enumerate(wrapped_interpretations):
                    if idx == 0:
                        lines.append(f"│ {cls.BOLD}{label:<20}{cls.RESET} │ {val_str:<7} │ {status_str} │ {text:<60} │")
                    else:
                        lines.append(f"│ {'':<20} │ {'':<7} │ {'':<12} │ {text:<60} │")
                lines.append(f"├──────────────────────┼─────────┼──────────────┼──────────────────────────────────────────────────────────────┤")
                
        # Tablo son çizgisi
        lines[-1] = f"└──────────────────────┴─────────┴──────────────┴──────────────────────────────────────────────────────────────┘"

        # 4. Dominant Mizaç Bloğu (Premium Görünüm)
        dominant_temp = rules["dominant_temperament"]
        temp_explanation = rules["temperament_explanation"]
        
        # Mizaç renk seçimi
        temp_color = cls.CYAN
        if "Demevî" in dominant_temp:
            temp_color = cls.YELLOW
        elif "Safravî" in dominant_temp:
            temp_color = cls.RED
        elif "Balgamî" in dominant_temp:
            temp_color = cls.BLUE
        elif "Sevdavî" in dominant_temp:
            temp_color = cls.GREEN

        lines.append(f"\n{cls.BOLD}🌟 DOMİNANT MİZAÇ RAPORU (TEMPERAMENT):{cls.RESET}")
        lines.append(f"┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
        lines.append(f"┃ Mizaç Türü: {temp_color}{cls.BOLD}{dominant_temp:<69}{cls.RESET}┃")
        lines.append(f"┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫") # Düzeltme
        
        wrapped_explanation = cls._wrap_text(temp_explanation, 81)
        for text in wrapped_explanation:
            lines.append(f"┃ {text:<81} ┃")
            
        lines.append(f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")
        
        # Skorlar
        lines.append(f"\n📊 Mizaç Element Dağılımı:")
        for name, score in rules["temperament_scores"].items():
            bar_len = int(score * 2) # Ölçeklendi
            bar_len = min(12, max(0, bar_len))
            bar = "█" * bar_len + "░" * (12 - bar_len)
            lines.append(f" ├─ {name:<30}: [{cls.CYAN}{bar}{cls.RESET}] ({score:.1f} puan)")
            
        # Son çizgiyi düzelt
        lines[-1] = lines[-1].replace("├─", "└─")
        
        lines.append("\n" + cls.BOLD + "⚠️ Not: " + cls.RESET + "Bu analiz tamamen Erzurumlu İbrahim Hakkı'nın 18. yüzyıldaki eseri 'Marifetname'de yer alan fizyonomi (İlm-i Sima) kurallarının geometrik bir uyarlamasıdır. Bilimsel bir kesinlik taşımamaktadır.\n")
        
        return "\n".join(lines)
        
    @staticmethod
    def _wrap_text(text: str, width: int) -> list:
        """Uzun metinleri kelime sınırlarına uyarak belirtilen genişliğe böler."""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            word_len = len(word)
            if current_length + word_len + len(current_line) <= width:
                current_line.append(word)
                current_length += word_len
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = word_len
                
        if current_line:
            lines.append(" ".join(current_line))
            
        return lines
