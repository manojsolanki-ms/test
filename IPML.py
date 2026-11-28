#===========================================================
# (1) Basics of Python Programming
#===========================================================

import numpy as np
from scipy import ndimage
from PIL import Image
from matplotlib import pyplot as plt
from skimage import io, color, filters, transform, img_as_float, img_as_ubyte
from sympy import python



# # --------------------------------------------------
# # 1. Rotate Image
# # --------------------------------------------------
# def rotated(image):
#     """
#     Rotate the input image by 45 degrees.

#     Parameters:
#     image (ndarray): Input image to be rotated.

#     Returns:
#     ndarray: Rotated image.
#     """
#     return ndimage.rotate(image, 45)





# # --------------------------------------------------
# # 3. Resize Image
# # --------------------------------------------------
# def resized(image, new_shape):
#     """
#     Resize the input image to the specified shape.

#     Parameters:
#     image (ndarray): Input image to be resized.
#     new_shape (tuple): Desired shape of output image
#                        (height, width).

#     Returns:
#     ndarray: Resized image.
#     """
#     image_pil = Image.fromarray(image)

#     # PIL expects (width, height)
#     new_size = (new_shape[1], new_shape[0])

#     resized_image = image_pil.resize(new_size)

#     return np.array(resized_image)


# # --------------------------------------------------
# # 4. Gaussian Blur
# # --------------------------------------------------
# def blur(image, sigma):
#     """
#     Apply Gaussian blur to the input image.

#     Parameters:
#     image (ndarray): Input image to be blurred.
#     sigma (float): Standard deviation of Gaussian kernel.

#     Returns:
#     ndarray: Blurred image.
#     """
#     return ndimage.gaussian_filter(image, sigma=sigma)


# # --------------------------------------------------
# # 5. Read Input Image
# # --------------------------------------------------
# image_path = '/Volumes/Personal/IITG/VS CODE/test/Data Set/images/cameraman.bmp'

# img1 = np.array(Image.open(image_path))


# # --------------------------------------------------
# # 6. Apply Image Processing Operations
# # --------------------------------------------------
# rotated_img = rotated(img1)

# blurred_img = blur(img1, sigma=10)




# resized_img = resized(img1, new_shape=(50, 50))





# # --------------------------------------------------
# # 7. Display Results
# # --------------------------------------------------
# plt.figure(figsize=(12, 8))

# plt.subplot(2, 3, 1)
# plt.imshow(img1, cmap='gray')
# plt.title('Original Image')
# plt.axis('off')

# plt.subplot(2, 3, 2)
# plt.imshow(rotated_img, cmap='gray')
# plt.title('Rotated Image (45°)')
# plt.axis('off')


# plt.subplot(2, 3, 3)
# plt.imshow(resized_img, cmap='gray')
# plt.title('Resized Image (100 × 100)')
# plt.axis('off')

# plt.subplot(2, 3, 4)
# plt.imshow(blurred_img, cmap='gray')
# plt.title('Gaussian Blurred Image (σ = 2)')
# plt.axis('off')

# plt.tight_layout()
# plt.show()




#===========================================================
# (2) classes in the python programming
#===========================================================

# class cell:
#     pass
# cell_1 = cell() #instance 1
# cell_2 = cell() #instance 2

# print(cell_1)
# print(cell_2)

# cell_1.name = "cell_1"
# cell_1.x = 10
# cell_1.y = 20

# cell_2.name = "cell_2"
# cell_2.x = 30
# cell_2.y = 40

# # A cell stores a name and its position on a two-dimensional grid.
# class cell:
#     def __init__(self, name, x, y):
#         self.name = name
#         self.x = x
#         self.y = y

#     def cell_distence(self,other_cell):
#         # Calculate the straight-line (Euclidean) distance to another cell.
#         return ((self.x - other_cell.x)**2 + (self.y - other_cell.y)**2)**0.5

# # Create three cell instances at different grid coordinates.
# cell_1 = cell("cell_1", 10, 20)
# cell_2 = cell("cell_2", 30, 40)
# cell_3 = cell("cell_3", 50, 60)

# # Print each cell's name and coordinates.
# print(cell_1.name, cell_1.x, cell_1.y)
# print(cell_2.name, cell_2.x, cell_2.y)
# print(cell_3.name, cell_3.x, cell_3.y)

# # Measure and display the distances between consecutive cells.
# distance = cell_1.cell_distence(cell_2)
# print(f"Distance between {cell_1.name} and {cell_2.name}: {distance}")

# distance = cell_2.cell_distence(cell_3)
# print(f"Distance between {cell_2.name} and {cell_3.name}: {distance}")







# ===========================================================
# (3) Basics of image processing
# ===========================================================

# # Load the JPEG as an RGB NumPy array.
# my_image = io.imread('/Volumes/Personal/IITG/VS CODE/test/Data Set/images/color1.jpg')

# # 3.1 Darken the image by scaling its pixel values.
# dark_image = my_image * 0.5  # Darken the image by scaling pixel values.
# plt.imshow(dark_image)
# plt.show()

# # 3.2 Convert the RGB image into a 2D grayscale image and display it.
# gray_image = color.rgb2gray(my_image)
# plt.imshow(gray_image, cmap="gray")
# plt.show()

# # 3.3 Display the original color image for comparison.
# plt.imshow(my_image)
# plt.show()

# # 3.4 Print the original image's intensity range and dimensions.
# print("max:", my_image.max())
# print("min:", my_image.min())
# print("shape:", my_image.shape)

# # 3.5 Convert the original image to floating-point values and display it.
# my_flot_img = img_as_float(my_image)
# plt.imshow(my_flot_img)
# plt.show()

# # Print the floating-point image's intensity range and dimensions.
# print("flot max:", my_flot_img.max())
# print("flot min:", my_flot_img.min())
# print("flot shape:", my_flot_img.shape)

# # 3.6 Create a random 10-by-10 image and inspect its values.
# img = np.random.random([10, 10])  # Create a random 10x10 image
# plt.imshow(img)
# # plt.show()
# # print(img)
# print("max:", img.max())
# print("min:", img.min())

# # Convert the random image to floating-point values and display it.
# my_flot_img = img_as_float(img)
# print("flot max:", my_flot_img.max())
# print("flot min:", my_flot_img.min())
# plt.imshow(my_flot_img)
# plt.show()

# # Create a copy so the original image stays unchanged.
# border_width = 10
# border_color = [25, 18, 44] 
# bordered_image = my_image.copy()

# # Color the top, bottom, left, and right edges red.
# bordered_image[:border_width, :, :] = border_color
# bordered_image[-border_width:, :, :] = border_color
# bordered_image[:, :border_width, :] = border_color
# bordered_image[:, -border_width:, :] = border_color

# plt.imshow(bordered_image)
# plt.show()


# my_image[10:600, 10:400,:] = [120,40,200]  # Change a specific region to a new color
# plt.imshow(my_image)
# plt.show()

 
# ===========================================================
# (4) various ways to read and write images
# ===========================================================

# # 4.1 Read an image using PIL and display it.
# image_path = '/Volumes/Personal/IITG/VS CODE/test/Data Set/images/cameraman.bmp'
# img = Image.open(image_path)
# plt.imshow(img)
# plt.show()

# # 4.2 Read an image using skimage and display it.
# img = io.imread(image_path)
# plt.imshow(img)
# plt.show()

# # 4.3 Read an image using OpenCV and display it.
# import cv2
# img = cv2.imread(image_path)
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convert BGR to RGB for correct color display
# plt.imshow(img_rgb)       

# # 4.4 Write an image using PIL.
# output_path = '/Volumes/Personal/IITG/VS CODE/test/Data Set/images/output_image_pil.jpg'
# img.save(output_path)

# # 4.5 Write an image using skimage.
# output_path = '/Volumes/Personal/IITG/VS CODE/test/Data Set/images/output_image_skimage.jpg'
# io.imsave(output_path, img)   

# # 4.6 Write an image using OpenCV.
# output_path = '/Volumes/Personal/IITG/VS CODE/test/Data Set/images/output_image_opencv.jpg'
# img_bgr = cv2.cvtColor(img_rgb, cv2.COLOR     

# RGB2BGR)  # Convert RGB back to BGR for OpenCV
# cv2.imwrite(output_path, img_bgr)         


# create a random color image and display it.
# random_image = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)  # Create a random color image
# plt.imshow(random_image)
# plt.show()    










