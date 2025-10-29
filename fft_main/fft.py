"""Functions for calculating the
direct and inverse Fourier transform for a 2D image
"""
import numpy as np
from math import log2, ceil

def calculate_2dft(input):
    """Direct Fourier transform """
    img = np.asarray(input.convert('RGB'))
    img = inter(img)
    Rfft = np.fft.fft2(img[:, :, 0])
    Gfft = np.fft.fft2(img[:, :, 1])
    Bfft = np.fft.fft2(img[:, :, 2])
    Rfft = np.fft.fftshift(Rfft)
    Gfft = np.fft.fftshift(Gfft)
    Bfft = np.fft.fftshift(Bfft)
    size_im = Rfft.shape
    P_out = np.zeros((size_im[0], size_im[1], 3), dtype = np.complex128)
    P_out[:,:,0] = Rfft[:,:]
    P_out[:,:,1] = Gfft[:,:]
    P_out[:,:,2] = Bfft[:,:]
    return P_out

def calculate_2dift(input, img_shape = None):
    """"Inverse Fourier transform"""
    if img_shape is None:
        size = (0, 0)
    else: size = img_shape
    Rifft = input[:, :, 0]
    Gifft = input[:, :, 1]
    Bifft = input[:, :, 2]
    Rifft = np.fft.ifftshift(Rifft)
    Gifft = np.fft.ifftshift(Gifft)
    Bifft = np.fft.ifftshift(Bifft)
    Rifft = np.fft.ifft2(Rifft)
    Gifft = np.fft.ifft2(Gifft)
    Bifft = np.fft.ifft2(Bifft)
    size_im = Rifft.shape
    P_out2 = np.zeros((size_im[0], size_im[1], 3), dtype = np.complex128)
    P_out2[:,:,0] = Rifft[:,:]
    P_out2[:,:,1] = Gifft[:,:]
    P_out2[:,:,2] = Bifft[:,:]
    P_out2 = P_out2.real
    P_out2 = np.int16(P_out2)
    l = int( (size_im[0] - size[1])//2)
    h = int((size_im[0] - size[0])//2)
    out_img = np.zeros((size[1], size[0], 3), dtype='int16')
    out_img[:,:,:] = P_out2[l:l+size[1], h :h + size[0],:]
    return out_img

def inter (input):
    """Internal function.
    Image interpolation function.
    Returns a rectangular np.array with a side of 2^n.
    """
    size = input.shape
    max_side = max(size)
    base_side = log2(max_side)
    base_side = ceil(base_side)
    side = 2 ** base_side
    new_img = np.zeros((side, side, 3), dtype='int16')
    l = int( (side - size[0])//2)
    h = int((side - size[1])//2)
    new_img[l:l+size[0], h :h + size[1],:] = input[:,:,:]
    return new_img






