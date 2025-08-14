import cv2
import numpy as np
import os
import base64
from PIL import Image
import io

class FacialRecognitionService:
    def __init__(self, upload_folder):
        self.upload_folder = upload_folder
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
    def base64_to_image(self, base64_string):
        """Converte string base64 para imagem OpenCV"""
        try:
            # Remove o prefixo data:image se presente
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            # Decodifica base64
            image_data = base64.b64decode(base64_string)
            
            # Converte para PIL Image
            pil_image = Image.open(io.BytesIO(image_data))
            
            # Converte para array numpy
            image_array = np.array(pil_image)
            
            # Converte RGB para BGR (formato OpenCV)
            if len(image_array.shape) == 3:
                image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
            
            return image_array
        except Exception as e:
            print(f"Erro ao converter base64 para imagem: {e}")
            return None
    
    def detect_face(self, image):
        """Detecta faces na imagem"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        return faces
    
    def extract_face_features(self, image):
        """Extrai características básicas da face"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) == 0:
                return None
            
            # Pega a maior face detectada
            face = max(faces, key=lambda x: x[2] * x[3])
            x, y, w, h = face
            
            # Extrai a região da face
            face_roi = gray[y:y+h, x:x+w]
            
            # Redimensiona para tamanho padrão
            face_roi = cv2.resize(face_roi, (100, 100))
            
            # Calcula histograma como característica básica
            hist = cv2.calcHist([face_roi], [0], None, [256], [0, 256])
            
            # Normaliza o histograma
            hist = cv2.normalize(hist, hist).flatten()
            
            return {
                'histogram': hist.tolist(),
                'face_region': face_roi.tolist(),
                'face_coords': face.tolist()
            }
        except Exception as e:
            print(f"Erro ao extrair características: {e}")
            return None
    
    def compare_faces(self, features1, features2):
        """Compara duas faces usando correlação de histogramas"""
        try:
            if not features1 or not features2:
                return 0.0
            
            hist1 = np.array(features1['histogram'])
            hist2 = np.array(features2['histogram'])
            
            # Calcula correlação entre histogramas
            correlation = cv2.compareHist(hist1, hist2, cv2.HISTCMP_CORREL)
            
            return correlation
        except Exception as e:
            print(f"Erro ao comparar faces: {e}")
            return 0.0
    
    def recognize_employee(self, image_base64, funcionarios_data):
        """Reconhece funcionário na imagem"""
        try:
            # Converte imagem base64 para OpenCV
            current_image = self.base64_to_image(image_base64)
            if current_image is None:
                return None, "Erro ao processar imagem"
            
            # Extrai características da imagem atual
            current_features = self.extract_face_features(current_image)
            if current_features is None:
                return None, "Nenhuma face detectada na imagem"
            
            best_match = None
            best_score = 0.0
            threshold = 0.6  # Limiar de confiança
            
            # Compara com cada funcionário cadastrado
            for funcionario in funcionarios_data:
                try:
                    # Carrega imagem do funcionário
                    image_path = os.path.join(self.upload_folder, funcionario['imagem_facial_path'])
                    if not os.path.exists(image_path):
                        continue
                    
                    stored_image = cv2.imread(image_path)
                    if stored_image is None:
                        continue
                    
                    # Extrai características da imagem armazenada
                    stored_features = self.extract_face_features(stored_image)
                    if stored_features is None:
                        continue
                    
                    # Compara características
                    score = self.compare_faces(current_features, stored_features)
                    
                    if score > best_score and score > threshold:
                        best_score = score
                        best_match = funcionario
                        
                except Exception as e:
                    print(f"Erro ao processar funcionário {funcionario.get('id', 'unknown')}: {e}")
                    continue
            
            if best_match:
                return best_match, f"Funcionário reconhecido com {best_score:.2%} de confiança"
            else:
                return None, "Funcionário não reconhecido"
                
        except Exception as e:
            print(f"Erro no reconhecimento facial: {e}")
            return None, f"Erro no reconhecimento: {str(e)}"
    
    def validate_face_image(self, image_base64):
        """Valida se a imagem contém uma face válida"""
        try:
            image = self.base64_to_image(image_base64)
            if image is None:
                return False, "Erro ao processar imagem"
            
            faces = self.detect_face(image)
            
            if len(faces) == 0:
                return False, "Nenhuma face detectada na imagem"
            elif len(faces) > 1:
                return False, "Múltiplas faces detectadas. Use uma imagem com apenas uma pessoa"
            else:
                return True, "Face válida detectada"
                
        except Exception as e:
            return False, f"Erro na validação: {str(e)}"

