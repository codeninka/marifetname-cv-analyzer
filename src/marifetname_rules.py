from typing import Dict, Any, List

class MarifetnameRuleEngine:
    """
    Erzurumlu İbrahim Hakkı Hazretleri'nin Marifetname adlı eserindeki
    İlm-i Sima (fizyonomi) kurallarını temel alan yorumlama ve kural motoru.
    Gelişmiş yüz analizleri (ten rengi, göz rengi, kırışıklıklar vb.) içerir.
    """

    def analyze_ratios(self, ratios: Dict[str, Any]) -> Dict[str, Any]:
        """
        Geometrik oranları ve nitel özellikleri (renk, doku vb.) alır,
        Marifetname kurallarına göre analiz eder ve detaylı rapor oluşturur.
        """
        evaluations = {}
        temperament_scores = {
            "Demevî (Hava - Sıcak/Nemli)": 0.0,
            "Safravî (Ateş - Sıcak/Kuru)": 0.0,
            "Balgamî (Su - Soğuk/Nemli)": 0.0,
            "Sevdavî (Toprak - Soğuk/Kuru)": 0.0
        }

        # 1. Alın Analizi
        forehead = ratios.get("forehead_ratio", 0.33)
        if forehead > 0.36:
            evaluations["forehead"] = {
                "feature": "Geniş ve Yüksek Alın",
                "value": forehead,
                "interpretation": "Alnı enli ve yüksek olan; son derece akıllı, uyanık, yüksek anlayışlı, vakarlı ve ileri görüşlü olur. Derin ilimlere ve hikmete eğilimi yüksektir.",
                "status": "Geniş"
            }
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.5
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.0
        elif forehead < 0.28:
            evaluations["forehead"] = {
                "feature": "Dar ve Kısa Alın",
                "value": forehead,
                "interpretation": "Alnı dar ve kısa olan; hisleriyle acele karar veren, dar görüşlü, pratik işlere yatkın fakat inatçı ve tez canlı tabiatlı olur.",
                "status": "Dar"
            }
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.5
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.0
        else:
            evaluations["forehead"] = {
                "feature": "Mutedil (Dengeli) Alın",
                "value": forehead,
                "interpretation": "Alnı mutedil olan; adaletli, dürüst, aklıselim sahibi ve dengeli bir mizaca sahiptir. Öğrenmeye açıktır.",
                "status": "Normal"
            }

        # 2. Göz Büyüklüğü Analizi
        eye_size = ratios.get("eye_size_ratio", 0.20)
        if eye_size > 0.22:
            evaluations["eye_size"] = {
                "feature": "Büyük ve Belirgin Gözler",
                "value": eye_size,
                "interpretation": "Gözleri büyük olan; cömert, cesur, açık kalpli, sevecen, sanata ve güzelliğe son derece duyarlı bir tabiata sahiptir.",
                "status": "Büyük"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 2.0
        elif eye_size < 0.17:
            evaluations["eye_size"] = {
                "feature": "Küçük Gözler",
                "value": eye_size,
                "interpretation": "Gözleri küçük olan; kurnaz, ketum (sır saklayan), son derece tedbirli, zeki, analitik fakat içine kapanık bir mizaç taşır.",
                "status": "Küçük"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 2.0
        else:
            evaluations["eye_size"] = {
                "feature": "Mutedil Gözler",
                "value": eye_size,
                "interpretation": "Gözleri mutedil olan; güvenilir, vefakar, olayları olduğu gibi değerlendirebilen, huzurlu bir tabiata sahiptir.",
                "status": "Normal"
            }

        # 3. Göz Aralığı Analizi
        eye_dist = ratios.get("eye_distance_ratio", 0.21)
        if eye_dist > 0.24:
            evaluations["eye_distance"] = {
                "feature": "Açık Göz Aralığı",
                "value": eye_dist,
                "interpretation": "Gözlerinin arası açık olan; gamsız, rahat, geniş fikirli, detaylarda boğulmayan, iyimser ve hoşgörülü olur.",
                "status": "Geniş"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.0
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.0
        elif eye_dist < 0.18:
            evaluations["eye_distance"] = {
                "feature": "Yakın Göz Aralığı",
                "value": eye_dist,
                "interpretation": "Gözlerinin arası yakın olan; son derece titiz, dikkatli, detaycı, odaklanma yeteneği yüksek, kuşkucu ve hassas mizaçlıdır.",
                "status": "Dar"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.5
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        else:
            evaluations["eye_distance"] = {
                "feature": "Mutedil Göz Aralığı",
                "value": eye_dist,
                "interpretation": "Göz aralığı dengeli olan; ikili ilişkilerde dengeli, toplumsal uyumu yüksek ve sağduyulu bir yapıdadır.",
                "status": "Normal"
            }

        # 4. Burun Uzunluğu Analizi
        nose_len = ratios.get("nose_length_ratio", 0.23)
        if nose_len > 0.26:
            evaluations["nose_length"] = {
                "feature": "Uzun Burun",
                "value": nose_len,
                "interpretation": "Burnu uzun ve düzgün olan; vakarlı, sabırlı, şeref ve haysiyetine düşkün, adalet duygusu gelişmiş ve idareci (lider) vasıflara sahiptir.",
                "status": "Uzun"
            }
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.5
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        elif nose_len < 0.20:
            evaluations["nose_length"] = {
                "feature": "Kısa Burun",
                "value": nose_len,
                "interpretation": "Burnu kısa olan; enerjik, aceleci, çabuk heyecanlanan, dinamik, neşeli fakat çabuk parlayan bir yapıya sahiptir.",
                "status": "Kısa"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.5
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        else:
            evaluations["nose_length"] = {
                "feature": "Mutedil Burun",
                "value": nose_len,
                "interpretation": "Burnu mutedil olan; sakin, kanaatkar, aşırılıklardan kaçınan, orta yolu tercih eden dengeli bir mizaca sahiptir.",
                "status": "Normal"
            }

        # 5. Burun Genişliği Analizi
        nose_width = ratios.get("nose_width_ratio", 0.25)
        if nose_width > 0.28:
            evaluations["nose_width"] = {
                "feature": "Geniş / Yayvan Burun",
                "value": nose_width,
                "interpretation": "Burnu geniş ve yayvan olan; cesur, cömert, koruyucu, sahiplenici fakat bazen öfkeli ve celalli mizaçlı olur.",
                "status": "Geniş"
            }
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.5
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.0
        elif nose_width < 0.22:
            evaluations["nose_width"] = {
                "feature": "Dar Burun",
                "value": nose_width,
                "interpretation": "Burnu dar olan; hassas, seçici, estetik zevkleri yüksek, detaylara önem veren ve narin tabiatlı biridir.",
                "status": "Dar"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.5
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.0
        else:
            evaluations["nose_width"] = {
                "feature": "Mutedil Burun Genişliği",
                "value": nose_width,
                "interpretation": "Burun genişliği mutedil olan; işinde gayretli, uyumlu ve dengeli bir karaktere sahiptir.",
                "status": "Normal"
            }

        # 6. Dudak Kalınlığı Analizi
        lip = ratios.get("lip_thickness_ratio", 0.06)
        if lip > 0.08:
            evaluations["lip_thickness"] = {
                "feature": "Etli (Kalın) Dudaklar",
                "value": lip,
                "interpretation": "Dudakları kalın olan; cömert, konuşkan, dünya nimetlerine ve sosyal ortamlara düşkün, sıcakkanlı ve cana yakın olur.",
                "status": "Kalın"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 2.0
        elif lip < 0.04:
            evaluations["lip_thickness"] = {
                "feature": "İnce Dudaklar",
                "value": lip,
                "interpretation": "Dudakları ince olan; hitabet yeteneği güçlü, zeki, eleştirel düşünceye sahip, sır saklamayı bilen ve kararlı biridir.",
                "status": "İnce"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.5
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        else:
            evaluations["lip_thickness"] = {
                "feature": "Mutedil Dudaklar",
                "value": lip,
                "interpretation": "Dudakları mutedil olan; ölçülü ve tartarak konuşan, dengeli, ne aşırı konuşkan ne de tamamen sessiz biridir.",
                "status": "Normal"
            }

        # 7. Çene Analizi
        chin = ratios.get("chin_ratio", 0.10)
        if chin > 0.12:
            evaluations["chin"] = {
                "feature": "Belirgin / Uzun Çene",
                "value": chin,
                "interpretation": "Çenesi uzun ve belirgin olan; azimli, son derece kararlı, iradesi güçlü, sözünün eri, hedefine odaklanan ve lider ruhludur.",
                "status": "Uzun"
            }
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 2.0
        elif chin < 0.08:
            evaluations["chin"] = {
                "feature": "Küçük / Geride Çene",
                "value": chin,
                "interpretation": "Çenesi küçük ve hafif geride olan; son derece yumuşak huylu, uyumlu, çatışmadan kaçınan ve barışçıl mizaçlıdır.",
                "status": "Küçük"
            }
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 2.0
        else:
            evaluations["chin"] = {
                "feature": "Mutedil Çene",
                "value": chin,
                "interpretation": "Çenesi mutedil olan; dengeli kararlar alan, hakkaniyet gözeten ve güvenilir bir tabiata sahiptir.",
                "status": "Normal"
            }

        # 8. Çene Genişliği / Oval Analizi
        jaw_w = ratios.get("jaw_width_ratio", 0.50)
        if jaw_w > 0.55:
            evaluations["jaw_width"] = {
                "feature": "Geniş / Köşeli Çene Hattı",
                "value": jaw_w,
                "interpretation": "Çene hattı geniş olan; fiziksel ve ruhsal dayanıklılığı yüksek, cesur, inatçı, koruyucu ve mücadeleci biridir.",
                "status": "Geniş"
            }
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.5
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.0
        elif jaw_w < 0.45:
            evaluations["jaw_width"] = {
                "feature": "Dar / İnce Çene Hattı",
                "value": jaw_w,
                "interpretation": "Çene hattı dar olan; entelektüel yönü çok güçlü, zarif, son derece duygusal, narin ve estetik mizaçlıdır.",
                "status": "Dar"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.5
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.0
        else:
            evaluations["jaw_width"] = {
                "feature": "Mutedil Çene Hattı",
                "value": jaw_w,
                "interpretation": "Çene hattı mutedil olan; istikrarlı, dengeli ve sosyal uyumu yüksek bir yapıdadır.",
                "status": "Normal"
            }

        # 9. Yüz Ovali (Şekli)
        face_shape = ratios.get("face_shape_index", 1.28)
        if face_shape > 1.35:
            evaluations["face_shape"] = {
                "feature": "Oval / Uzun Yüz",
                "value": face_shape,
                "interpretation": "Yüzü uzun (oval) olan; derin düşünen, sakin, içsel huzura önem veren, ciddi, ölçülü ve hayal gücü geniş biridir.",
                "status": "Uzun"
            }
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.5
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.0
        elif face_shape < 1.20:
            evaluations["face_shape"] = {
                "feature": "Yuvarlak Yüz",
                "value": face_shape,
                "interpretation": "Yüzü yuvarlak olan; neşeli, son derece sosyal, konuşkan, insan canlısı, hoşgörülü ve hayat dolu bir mizaç taşır.",
                "status": "Yuvarlak"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 2.0
        else:
            evaluations["face_shape"] = {
                "feature": "Dengeli Yüz Ovali",
                "value": face_shape,
                "interpretation": "Yüz şekli dengeli olan; pratik zekası gelişmiş, çalışkan, disiplinli, gerçekçi ve son derece güvenilir biridir.",
                "status": "Normal"
            }

        # 10. Kaş Aralığı Analizi
        eyebrow_dist = ratios.get("eyebrow_distance_ratio", 0.12)
        if eyebrow_dist > 0.15:
            evaluations["eyebrow_distance"] = {
                "feature": "Açık Kaş Aralığı",
                "value": eyebrow_dist,
                "interpretation": "Kaşlarının arası açık olan; son derece hoşgörülü, geniş gönüllü, kıskançlık ve kinden uzak, barışçıl ve huzur veren biridir.",
                "status": "Geniş"
            }
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.0
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.5
        elif eyebrow_dist < 0.09:
            evaluations["eyebrow_distance"] = {
                "feature": "Yakın / Çatık Kaş Aralığı",
                "value": eyebrow_dist,
                "interpretation": "Kaşları birbirine yakın olan; son derece titiz, sahipleniciliği veya kıskançlığı yüksek, kararlı, tutkulu ve ciddi biridir.",
                "status": "Dar"
            }
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.5
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        else:
            evaluations["eyebrow_distance"] = {
                "feature": "Mutedil Kaş Aralığı",
                "value": eyebrow_dist,
                "interpretation": "Kaş aralığı mutedil olan; adil, dengeli, duygularını iyi yöneten ve makul ölçülerde davranan bir mizaca sahiptir.",
                "status": "Normal"
            }

        # =====================================================================
        # YENİ EKLENEN FİZYONOMİ ÖZELLİKLERİ (Marifetname Birebir Yorumlar)
        # =====================================================================

        # 11. Ten Rengi Analizi
        skin_tone = ratios.get("skin_tone", "Beyaz / Açık")
        skin_interpretations = {
            "Beyaz / Açık": "Yüzü beyaz olan; son derece yumuşak huylu, naif, hassas, iyi niyetli, temiz kalpli ve saygılı bir mizaca sahiptir.",
            "Esmer": "Yüzü esmer/koyu olan; son derece sabırlı, kararlı, vefakar, dayanıklı, vakarlı ve sadık bir karaktere sahiptir.",
            "Pembe / Kızıl": "Yüzü kırmızıya çalan (pembe/kızıl) olan; neşeli, cana yakın, konuşkan, hayata bağlı fakat çabuk parlayan (öfkeli) bir mizaç taşır.",
            "Sarımtırak / Solgun": "Yüzü sarıya çalan olan; hassas, kaygılı, derin düşünceli, melankoliye, kaygıya ve içe kapanmaya eğilimli bir tabiata sahiptir."
        }
        evaluations["skin_tone"] = {
            "feature": "Yüz/Ten Rengi",
            "value": 0.0, # Nitel özellik
            "status": skin_tone,
            "interpretation": skin_interpretations.get(skin_tone, skin_interpretations["Beyaz / Açık"])
        }
        # Ten renginin mizaç skoruna katkısı
        if skin_tone == "Pembe / Kızıl":
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.5
        elif skin_tone == "Beyaz / Açık":
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 1.5
        elif skin_tone == "Esmer":
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.0
        elif skin_tone == "Sarımtırak / Solgun":
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 2.0

        # 12. Göz Rengi Analizi
        eye_color = ratios.get("eye_color", "Siyah / Koyu Kahve")
        eye_color_interpretations = {
            "Siyah / Koyu Kahve": "Gözü siyah veya koyu kahve olan; sadakat ve vefaya son derece değer veren, sır tutabilen, ağırbaşlı ve sabırlıdır.",
            "Mavi / Çakır": "Gözü mavi/çakır (açık renk) olan; keskin bir zekaya, pratik çözüm yeteneğine sahip, aktif, girişimci fakat bazen mesafeli tabiatlıdır.",
            "Elâ / Yeşil": "Gözü elâ veya yeşil olan; mutedil, son derece duygusal, estetik yönü gelişmiş, sevecen ve sanatsal duyarlılığı yüksek biridir."
        }
        evaluations["eye_color"] = {
            "feature": "Göz Rengi",
            "value": 0.0,
            "status": eye_color,
            "interpretation": eye_color_interpretations.get(eye_color, eye_color_interpretations["Siyah / Koyu Kahve"])
        }
        # Göz renginin mizaç skoruna katkısı
        if eye_color == "Mavi / Çakır":
            temperament_scores["Safravî (Ateş - Sıcak/Kuru)"] += 1.0
        elif eye_color == "Elâ / Yeşil":
            temperament_scores["Demevî (Hava - Sıcak/Nemli)"] += 1.0
        elif eye_color == "Siyah / Koyu Kahve":
            temperament_scores["Balgamî (Su - Soğuk/Nemli)"] += 0.5
            temperament_scores["Sevdavî (Toprak - Soğuk/Kuru)"] += 1.0

        # 13. Alın Çizgileri / Kırışıklıkları
        wrinkles = ratios.get("forehead_wrinkles", "Çizgisiz / Düzgün")
        wrinkle_interpretations = {
            "Çok Çizgili / Kırışık": "Alnı çok çizgili ve kırışık olan; çok düşünen, hayat tecrübesi yüksek, olgun fakat endişeye ve kaygıya (vesvese) eğilimli bir mizaca sahiptir.",
            "Çizgisiz / Düzgün": "Alnı çizgisiz, berrak ve düzgün olan; kaygısız, iyimser, iç huzuruna sahip, sakin, rahat tabiatlı ve hoşgörülüdür."
        }
        evaluations["forehead_wrinkles"] = {
            "feature": "Alın Çizgileri",
            "value": 0.0,
            "status": wrinkles,
            "interpretation": wrinkle_interpretations.get(wrinkles, wrinkle_interpretations["Çizgisiz / Düzgün"])
        }

        # 14. Baş Büyüklüğü
        head_size = ratios.get("head_size", "Mutedil / Dengeli")
        head_interpretations = {
            "Büyük / Geniş": "Başı büyük olanın; aklı ve kavrayışı son derece çok, hafızası kuvvetli, ilme eğilimli ve yönetici vasıfları yüksektir.",
            "Küçük / Dar": "Başı küçük olanın; pratik zekası gelişmiş, hızlı karar verebilen, son derece hareketli ve pratik işlerde becerikli bir tabiatı vardır.",
            "Mutedil / Dengeli": "Başı mutedil olan; kararlarında dengeli, ölçülü davranan, toplumsal adalet ve makuliyeti önemseyen bir mizaca sahiptir."
        }
        evaluations["head_size"] = {
            "feature": "Baş Büyüklüğü",
            "value": 0.0,
            "status": head_size,
            "interpretation": head_interpretations.get(head_size, head_interpretations["Mutedil / Dengeli"])
        }

        # Dominant Mizaç Tespiti
        dominant_temp = max(temperament_scores, key=temperament_scores.get)
        
        # Mizaç açıklaması
        temp_explanations = {
            "Demevî (Hava - Sıcak/Nemli)": "Hava unsurunu temsil eder. Neşeli, sosyal, cömert, cana yakın, konuşkan ve iyimser bir karaktere sahiptir. Çabuk arkadaş kurar, dostluğa önem verir.",
            "Safravî (Ateş - Sıcak/Kuru)": "Ateş unsurunu temsil eder. Kararlı, cesur, enerjik, hedefe odaklı, lider ruhlu, fakat sabırsız ve çabuk öfkelenebilen bir tabiatı vardır.",
            "Balgamî (Su - Soğuk/Nemli)": "Su unsurunu temsil eder. Sakin, sabırlı, barışçıl, yumuşak huylu, uyumlu, çatışmadan kaçınan, dinlemeyi seven ve derinlikli bir iç dünyaya sahiptir.",
            "Sevdavî (Toprak - Soğuk/Kuru)": "Toprak unsurunu temsil eder. Son derece temiz, titiz, detaycı, analitik, sır saklamayı bilen (ketum), tedbirli, melankolik ve kararlı bir yapı taşır."
        }

        return {
            "evaluations": evaluations,
            "temperament_scores": temperament_scores,
            "dominant_temperament": dominant_temp,
            "temperament_explanation": temp_explanations[dominant_temp]
        }
