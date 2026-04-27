import cv2
from cvzone.HandTrackingModule  import HandDetector



cap=cv2.VideoCapture(0)
cap.set(3,1240)
cap.set(4,780)
detector = HandDetector(detectionCon=0.8)

while True:
    success, img=cap.read()
    hands, img= detector.findHands(img)
    if hands:
        hand1=hands[0]
        lmList =hand1["lmList"]
        bbox=hand1["bbox"]
    cv2.rectangle(img,(100,100),(200,200),(0,255,0),cv2.FILLED)
    cv2.putText(img,"Q",(130,160),cv2.FONT_HERSHEY_PLAIN,5,(0,0,0),5)
    cv2.imshow("image",img)
    cv2.waitKey(1)