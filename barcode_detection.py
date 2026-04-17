import cv2
from pyzbar.pyzbar import decode

def extract_barcode_info(image_path):
    # Read the image
    image = cv2.imread(image_path)

    # Convert the image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Use pyzbar to decode barcodes
    barcodes = decode(gray)

    # Loop over the detected barcodes
    for barcode in barcodes:
        # Extract the data from the barcode
        barcode_data = barcode.data.decode("utf-8")
        print("Barcode Data:", barcode_data)

        # Draw a rectangle around the barcode
        rect_points = barcode.polygon
        if len(rect_points) == 4:
            rect_points = [(point.x, point.y) for point in rect_points]
            rect_points = [(int(x), int(y)) for x, y in rect_points]
            cv2.polylines(image, [rect_points], isClosed=True, color=(0, 255, 0), thickness=2)

    # Display the image with detected barcodes
    cv2.imshow("Barcode Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Specify the path to the image containing barcodes
    image_path = "2.jpg"
    
    # Call the function to extract barcode information
    extract_barcode_info(image_path)
