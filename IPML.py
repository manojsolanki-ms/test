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




# introduction to image processing using python programming language
# use of the skimage library for image processing tasks

img = io.imread('/Volumes/Personal/IITG/VS CODE/test/Data Set/images/cameraman.bmp')
from skimage.transform import resize, rescale, downscale_local_mean
# rescaled_image = rescale(img, 1/4, anti_aliasing=True)  # Rescale the image to half its size
# plt.imshow(rescaled_image, cmap='gray')
# plt.title('Rescaled Image (50%)')
# plt.axis('off')
# plt.show()

# resized_image = resize(img, (500, 500), anti_aliasing=True)  # Resize the image to 100x100 pixels
# plt.imshow(resized_image, cmap='gray')
# plt.title('Resized Image (500 × 500)')
# plt.axis('off')
# plt.show()

# downscaled_image = downscale_local_mean(img, (4, 4))  # Downscale the image by a factor of 4
# plt.imshow(downscaled_image, cmap='gray')
# plt.title('Downscaled Image (4x4)')
# plt.axis('off')
# plt.show()

# edge detection using skimage library
from skimage.filters import roberts, sobel, scharr, prewitt
edge_roberts = roberts(img)
edge_sobel = sobel(img)
edge_scharr = scharr(img)
edge_prewitt = prewitt(img)

# # plt.imshow(edge_roberts, cmap='gray')
# # plt.title('Roberts Edge Detection')
# # plt.axis('off')
# # plt.show()  

# # plt.imshow(edge_sobel, cmap='gray')
# # plt.title('Sobel Edge Detection')
# # plt.axis('off')
# # plt.show()  

# plot all types of edge detection results in subplots

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
edge_results = (
    (edge_roberts, 'Roberts Edge Detection'),
    (edge_sobel, 'Sobel Edge Detection'),
    (edge_scharr, 'Scharr Edge Detection'),
    (edge_prewitt, 'Prewitt Edge Detection'),
)

for ax, (edge_image, title) in zip(axes.flat, edge_results):
    ax.imshow(edge_image, cmap='gray')
    ax.set_title(title)
    ax.axis('off')

fig.tight_layout()
plt.show()


# Compare edge detection results using mean squared error (MSE).
from skimage.metrics import mean_squared_error

edge_names = [title.replace(' Edge Detection', '') for _, title in edge_results]
edge_images = [edge_image for edge_image, _ in edge_results]
original_image = img_as_float(img)
mse_matrix = np.zeros((len(edge_images), len(edge_images)), dtype=float)

for i in range(len(edge_images)):
    for j in range(i + 1, len(edge_images)):
        mse = mean_squared_error(edge_images[i], edge_images[j])
        mse_matrix[i, j] = mse
        mse_matrix[j, i] = mse

print('Pairwise MSE between edge detection results:')
print(f"{'':>10}" + ''.join(f'{name:>12}' for name in edge_names))
for name, row in zip(edge_names, mse_matrix):
    print(f'{name:>10}' + ''.join(f'{mse:12.6f}' for mse in row))

print('\nMSE of each edge map against the original image:')
for name, edge_image in zip(edge_names, edge_images):
    mse = mean_squared_error(original_image, edge_image)
    print(f'{name:>10}: {mse:.6f}')


# # the Canny edge detection algorithm is a multi-stage process that detects a wide range of edges in images.
# #  It involves several steps, including noise reduction, gradient calculation, non-maximum suppression, and edge tracking by hysteresis. 
# # The result is a binary image where edges are highlighted.
# from skimage.feature import canny
# # Apply Canny edge detection to the image.
# edges_canny = canny(img, sigma=5)  # Adjust sigma for different levels of smoothing
# plt.imshow(edges_canny, cmap='gray')
# plt.title('Canny Edge Detection')
# plt.axis('off')
# plt.show()



# from skimage import restoration
# psf = np.ones((3,3)) / 9  # Point Spread Function (PSF) for deconvolution
# # Apply denoising to the image using Non-Local Means Denoising.
# deconvolution = restoration.unsupervised_wiener(img, psf=psf)[0]  # Using the defined PSF
# plt.imshow(deconvolution, cmap='gray')
# plt.title('Deconvolution using Unsupervised Wiener Filter')
# plt.axis('off')
# plt.show()
# print("Deconvolution completed using Unsupervised Wiener Filter.")
# print(psf)






