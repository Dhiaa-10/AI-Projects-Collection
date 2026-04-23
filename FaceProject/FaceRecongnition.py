import face_recognition
import numpy as np
import cv2 as cv


def setup_camera():
    camera = cv.VideoCapture(0)

    if not camera.isOpened():
        print("Unable to open camera.")
        exit()

    return camera


def load_known_faces():
    print("Loading known faces")

    known_face_encodings = []
    known_face_names = []

    # تحميل صور عمر
    Omar_photo = face_recognition.load_image_file("Images/Omar.jpg")
    Omar_encodings = face_recognition.face_encodings(Omar_photo)
    if len(Omar_encodings) > 0:
        known_face_encodings.append(Omar_encodings[0])
        known_face_names.append("Omar")
    else:
        print("Warning: No face found in Omar.jpg")

    # تحميل صور ضياء
    Dia_photo = face_recognition.load_image_file("Images/Dia.jpg")
    Dia_encodings = face_recognition.face_encodings(Dia_photo)
    if len(Dia_encodings) > 0:
        known_face_encodings.append(Dia_encodings[0])
        known_face_names.append("Dia")
    else:
        print("Warning: No face found in Dia.jpg")

    if not known_face_encodings:
        print("Error: No known faces could be loaded. Please check your image files.")
        exit()

    return known_face_encodings, known_face_names


def detect_faces_in_frame(frame):
    small_frame = cv.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_frame = cv.cvtColor(small_frame, cv.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame)
    return face_locations, rgb_frame


def recognize_faces(face_locations, rgb_frame, known_face_encodings, known_face_names):
    face_names = []

    if not face_locations:
        return face_names

    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
        name = "Unknown"

        face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
        best_match_index = np.argmin(face_distances)

        if matches[best_match_index]:
            name = known_face_names[best_match_index]
            confidence = round((1 - face_distances[best_match_index]) * 100)
            print(f"Confidence: {confidence}% you are {name}")

        face_names.append(name)

    return face_names


def draw_rectangle(frame, face_locations, face_names):
    for (top, right, bottom, left), name in zip(face_locations, face_names):
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        color = (0, 0, 255) if name != "Unknown" else (0, 255, 0)
        cv.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv.putText(frame, name, (left, top - 15), cv.FONT_HERSHEY_SIMPLEX, 0.75, color, 2)


def main():
    camera = setup_camera()
    known_face_encodings, known_face_names = load_known_faces()

    print("To close the window press q")

    while True:
        ret, frame = camera.read()
        if not ret:
            break

        face_locations, rgb_frame = detect_faces_in_frame(frame)
        face_names = recognize_faces(face_locations, rgb_frame, known_face_encodings, known_face_names)
        draw_rectangle(frame, face_locations, face_names)

        cv.imshow('Face ID', frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv.destroyAllWindows()


if __name__ == "__main__":
    main()