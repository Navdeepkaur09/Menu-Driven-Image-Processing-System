import cv2 as cv

def resizeimg(img):
    width = img.shape[1]//2
    height = img.shape[0]//2
    dimensions = (width, height)
    return cv.resize(img, dimensions, interpolation=cv.INTER_CUBIC)

def color_space(img,choice):
    if(choice== 1):
        gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
        cv.imshow('Gray',gray)
        cv.imwrite('Gray.jpg',gray)
    elif(choice==2):
        hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
        cv.imshow('Hsv',hsv)
        cv.imwrite('HSV.jpg',hsv)
    elif(choice==3):
        lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
        cv.imshow('Lab',lab)
        cv.imwrite('Lab.jpg',lab)
    else:
        print('Invalid choice.')

while True:
    img_path = input("Enter image path: ")
    img = cv.imread(img_path)

    if img is None:
        print("Error: Image not found")
        continue
    print("What do you want to do?")
    print("1. Resize image(Note:Image will be resized to half of original image)\n2.Change color space\n3.Find Canny Edges")
    print("0. Exit")
    try:
        user = int(input("Enter choice: "))
    except:
        print("Please enter a valid number.")
        continue

    if user == 1:  
        cv.imshow('Image',img)
        resized = resizeimg(img)
        cv.imshow('Resized', resized)
        cv.imwrite('Resized.jpg',resized)
        cv.waitKey(2000) #automatically returns after 2000ms or we can say 2sec.
        cv.destroyAllWindows()

    elif user==2:
        choice=int(input("1.BGR to Grayscale\n2.BGR to HSV\n3.BGR to LAB\nEnter choice:"))
        color_space(img,choice)
        cv.waitKey(2000)
        cv.destroyAllWindows()
    
    elif user==3:
        blur=cv.GaussianBlur(img,(3,3),cv.BORDER_DEFAULT)
        edges=cv.Canny(blur,125,175)
        cv.imshow('Canny Edges',edges)
        cv.imwrite('Canny.jpg',edges)
        cv.waitKey(2000)
        cv.destroyAllWindows()
    else:
        break
