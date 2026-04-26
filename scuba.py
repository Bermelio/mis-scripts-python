import cv2
import mediapipe as mp
from mediapipe.tasks.python.vision import HandLandmarker, HandLandmarkerOptions, FaceLandmarker, FaceLandmarkerOptions, RunningMode
import pyglet

hand_options = HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.VIDEO,
    num_hands=1
)
face_options = FaceLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path="face_landmarker.task"),
    running_mode=RunningMode.VIDEO,
    num_faces=1
)

cap = cv2.VideoCapture(0)
meme = cv2.VideoCapture("scuba.mp4")
timestamp = 0
meme_visible = False

sonido = pyglet.media.load("scuba.mp3", streaming=False)
player = pyglet.media.Player()

with HandLandmarker.create_from_options(hand_options) as hand_detector, \
     FaceLandmarker.create_from_options(face_options) as face_detector:

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)

        hand_resultado = hand_detector.detect_for_video(mp_image, timestamp)
        face_resultado = face_detector.detect_for_video(mp_image, timestamp)
        timestamp += 1

        boca_cerca = False

        if hand_resultado.hand_landmarks and face_resultado.face_landmarks:
            mano = hand_resultado.hand_landmarks[0]
            cara = face_resultado.face_landmarks[0]

            boca_x = cara[13].x
            boca_y = cara[13].y
            palma_x = mano[9].x
            palma_y = mano[9].y

            distancia = ((palma_x - boca_x)**2 + (palma_y - boca_y)**2) ** 0.5

            if distancia < 0.15:
                boca_cerca = True

        if boca_cerca:
            ret_meme, frame_meme = meme.read()
            if not ret_meme:
                meme.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret_meme, frame_meme = meme.read()

            if not meme_visible:
                player.queue(sonido)
                player.play()

            frame_meme = cv2.resize(frame_meme, (400, 300))
            cv2.imshow("meme", frame_meme)
            meme_visible = True
        else:
            if meme_visible:
                player.pause()
                player.seek(0.0)
                cv2.destroyWindow("meme")
                meme.set(cv2.CAP_PROP_POS_FRAMES, 0)
                meme_visible = False

        cv2.imshow("Camara", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
meme.release()
cv2.destroyAllWindows()