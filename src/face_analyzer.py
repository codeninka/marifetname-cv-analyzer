import cv2
import mediapipe as mp
import numpy as np
from typing import Dict, Any, Tuple

class FaceAnalyzer:
    """
    MediaPipe kullanarak yüz tespiti yapan, 468 landmark noktasını çıkaran
    ve Marifetname fizyonomi kuralları için gelişmiş geometrik oranları,
    ten rengini, göz rengini ve alın kırışıklıklarını analiz eden sınıf.
    """
    
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        # refine_landmarks=True iris tespiti (468-477) için şarttır!
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=True,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5
        )

    @staticmethod
    def _calculate_distance(p1: np.ndarray, p2: np.ndarray) -> float:
        """İki nokta arasındaki Öklid mesafesini hesaplar."""
        return float(np.linalg.norm(p1 - p2))

    def analyze_face(self, image_path: str) -> Dict[str, Any]:
        """
        Verilen görsel yolundaki yüzü analiz eder, oranları ve renk/doku detaylarını döndürür.
        """
        image = cv2.imread(image_path)
        if image is None:
            return {
                "success": False,
                "error": f"Görsel yüklenemedi. Yolun doğru olduğunu kontrol edin: {image_path}"
            }
            
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        height, width, _ = rgb_image.shape
        
        # Yüz landmark tespiti yap
        results = self.face_mesh.process(rgb_image)
        
        if not results.multi_face_landmarks:
            return {
                "success": False,
                "error": "Görselde yüz tespit edilemedi."
            }
            
        face_landmarks = results.multi_face_landmarks[0]
        
        # Landmark koordinatlarını piksel cinsinden al
        landmarks = np.array([
            [lm.x * width, lm.y * height, lm.z * width] 
            for lm in face_landmarks.landmark
        ])
        
        # 1. Temel geometrik oranlar
        ratios = self._compute_ratios(landmarks)
        
        # 2. Gelişmiş Bilgisayarlı Görü Analizleri (Ten rengi, Göz rengi, Alın çizgileri)
        advanced_features = self._analyze_advanced_features(image, landmarks)
        ratios.update(advanced_features)
        
        return {
            "success": True,
            "image_size": (width, height),
            "ratios": ratios
        }

    def _compute_ratios(self, lm: np.ndarray) -> Dict[str, float]:
        """Landmark koordinatlarından fizyonomik oranları hesaplar."""
        # Yüz boyutları
        face_height = self._calculate_distance(lm[10], lm[152])
        face_width = self._calculate_distance(lm[234], lm[454])
        
        # Alın analizi
        forehead_height = self._calculate_distance(lm[10], lm[151])
        forehead_ratio = forehead_height / face_height
        
        # Göz analizi
        right_eye_width = self._calculate_distance(lm[33], lm[133])
        left_eye_width = self._calculate_distance(lm[362], lm[263])
        avg_eye_width = (right_eye_width + left_eye_width) / 2.0
        eye_size_ratio = avg_eye_width / face_width
        
        eye_distance = self._calculate_distance(lm[133], lm[362])
        eye_distance_ratio = eye_distance / face_width
        
        # Burun analizi
        nose_length = self._calculate_distance(lm[168], lm[1])
        nose_length_ratio = nose_length / face_height
        
        nose_width = self._calculate_distance(lm[129], lm[358])
        nose_width_ratio = nose_width / face_width
        
        # Dudak analizi
        lip_thickness = self._calculate_distance(lm[0], lm[17])
        lip_thickness_ratio = lip_thickness / face_height
        
        # Çene analizi
        chin_height = self._calculate_distance(lm[17], lm[152])
        chin_ratio = chin_height / face_height
        
        jaw_width = self._calculate_distance(lm[172], lm[397])
        jaw_width_ratio = jaw_width / face_width
        
        # Yüz Şekli
        face_shape_index = face_height / face_width
        
        # Kaş analizi
        eyebrow_distance = self._calculate_distance(lm[70], lm[300])
        eyebrow_distance_ratio = eyebrow_distance / face_width
        
        eyebrow_arch = abs(lm[105][1] - lm[70][1])
        right_eyebrow_width = self._calculate_distance(lm[70], lm[107] if len(lm) > 107 else lm[105])
        eyebrow_arch_ratio = eyebrow_arch / right_eyebrow_width if right_eyebrow_width > 0 else 0
        
        return {
            "face_height": float(face_height),
            "face_width": float(face_width),
            "forehead_ratio": float(forehead_ratio),
            "eye_size_ratio": float(eye_size_ratio),
            "eye_distance_ratio": float(eye_distance_ratio),
            "nose_length_ratio": float(nose_length_ratio),
            "nose_width_ratio": float(nose_width_ratio),
            "lip_thickness_ratio": float(lip_thickness_ratio),
            "chin_ratio": float(chin_ratio),
            "jaw_width_ratio": float(jaw_width_ratio),
            "face_shape_index": float(face_shape_index),
            "eyebrow_distance_ratio": float(eyebrow_distance_ratio),
            "eyebrow_arch_ratio": float(eyebrow_arch_ratio)
        }

    def _analyze_advanced_features(self, image: np.ndarray, lm: np.ndarray) -> Dict[str, Any]:
        """
        OpenCV görüntü analizleri ile ten rengi, göz rengi ve alın kırışıklıklarını çıkarır.
        """
        height, width, _ = image.shape
        features = {}
        
        # --- 1. Ten Rengi Analizi ---
        # Yanak bölgelerinden örnek alarak ortalama renk hesapla (sağ yanak: 117, sol yanak: 346)
        try:
            cheek_colors = []
            for pt in [lm[117], lm[346]]:
                px, py = int(pt[0]), int(pt[1])
                # Taşmayı önlemek için sınır kontrolü
                if 5 <= px < width - 5 and 5 <= py < height - 5:
                    # 5x5 piksel kare al
                    roi = image[py-2:py+3, px-2:px+3]
                    cheek_colors.append(np.mean(roi, axis=(0, 1)))
            
            if cheek_colors:
                # BGR sırasıyla ortalama
                avg_bgr = np.mean(cheek_colors, axis=0)
                # BGR -> HSV dönüşümü yaparak ton (Hue), Doygunluk (Saturation) ve Parlaklık (Value) çıkar
                color_pixel = np.uint8([[avg_bgr]])
                hsv = cv2.cvtColor(color_pixel, cv2.COLOR_BGR2HSV)[0][0]
                
                h, s, v = hsv[0], hsv[1], hsv[2]
                
                # Ten Rengi Sınıflandırma
                if v < 80:
                    skin_tone = "Esmer"
                elif s < 30 and v > 180:
                    skin_tone = "Beyaz / Açık"
                elif h < 15 or h > 165: # Kırmızımsı tonlar
                    skin_tone = "Pembe / Kızıl"
                elif 15 <= h <= 35 and s > 40: # Sarımtırak / buğday tonlar
                    skin_tone = "Sarımtırak / Solgun"
                else:
                    skin_tone = "Beyaz / Açık"
            else:
                skin_tone = "Mutedil / Buğday"
        except Exception:
            skin_tone = "Mutedil / Buğday"
            
        features["skin_tone"] = skin_tone

        # --- 2. Göz Rengi Analizi ---
        # Sağ göz irisi (MediaPipe refine landmark 468 merkez noktasıdır)
        try:
            # 468 noktasının varlığını kontrol et
            if len(lm) > 468:
                iris_center = lm[468]
                ix, iy = int(iris_center[0]), int(iris_center[1])
                
                if 3 <= ix < width - 3 and 3 <= iy < height - 3:
                    # Göz bebeği etrafındaki iristen renk örneği al
                    iris_roi = image[iy-2:iy+3, ix-2:ix+3]
                    avg_iris_bgr = np.mean(iris_roi, axis=(0, 1))
                    
                    # BGR -> HSV
                    iris_pixel = np.uint8([[avg_iris_bgr]])
                    iris_hsv = cv2.cvtColor(iris_pixel, cv2.COLOR_BGR2HSV)[0][0]
                    ih, isat, ival = iris_hsv[0], iris_hsv[1], iris_hsv[2]
                    
                    # Göz rengi sınıflandırma
                    if ival < 50 or (isat < 40 and ival < 100):
                        eye_color = "Siyah / Koyu Kahve"
                    elif 75 <= ih <= 130 and isat > 40: # Mavi tonları
                        eye_color = "Mavi / Çakır"
                    elif 35 <= ih < 75 and isat > 30:  # Yeşil/Elâ tonları
                        eye_color = "Elâ / Yeşil"
                    else:
                        eye_color = "Siyah / Koyu Kahve"
                else:
                    eye_color = "Siyah / Koyu Kahve"
            else:
                eye_color = "Belirlenemedi"
        except Exception:
            eye_color = "Belirlenemedi"
            
        features["eye_color"] = eye_color

        # --- 3. Alın Kırışıklıkları Analizi ---
        # Alın bölgesini (10 ile 9/151 arası dikey, 109 ile 338 arası yatay bölgeyi) kırp ve doku analizi yap
        try:
            # Alın köşelerini belirle
            top = int(lm[10][1])
            bottom = int(lm[151][1])
            left = int(lm[109][0])
            right = int(lm[338][0])
            
            # Sınır kontrolleri
            top = max(0, top)
            bottom = min(height, bottom)
            left = max(0, left)
            right = min(width, right)
            
            if bottom > top + 10 and right > left + 10:
                forehead_roi = image[top:bottom, left:right]
                # Griye çevir
                gray_forehead = cv2.cvtColor(forehead_roi, cv2.COLOR_BGR2GRAY)
                # Gürültü azalt
                blurred = cv2.GaussianBlur(gray_forehead, (3, 3), 0)
                # Canny ile kenar tespiti yap (kırışıklıkları yakalamak için)
                edges = cv2.Canny(blurred, 30, 100)
                
                # Kenar piksellerinin toplam alana oranı
                edge_ratio = np.sum(edges > 0) / float(edges.size)
                
                # Deneysel eşik: Kırışıklık oranı
                if edge_ratio > 0.04:
                    wrinkles = "Çok Çizgili / Kırışık"
                else:
                    wrinkles = "Çizgisiz / Düzgün"
            else:
                wrinkles = "Çizgisiz / Düzgün"
        except Exception:
            wrinkles = "Çizgisiz / Düzgün"
            
        features["forehead_wrinkles"] = wrinkles
        
        # --- 4. Baş Büyüklüğü Analizi ---
        # Başın yüz genişliği oranına göre dolaylı tahmini
        face_width_ratio = (lm[454][0] - lm[234][0]) / width
        if face_width_ratio > 0.65:
            head_size = "Büyük / Geniş"
        elif face_width_ratio < 0.45:
            head_size = "Küçük / Dar"
        else:
            head_size = "Mutedil / Dengeli"
            
        features["head_size"] = head_size

        return features
