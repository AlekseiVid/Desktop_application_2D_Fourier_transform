# 2D Fourier Transform

Project name is a 2D Fourier Transform that allows to transform images into a Fourier spectrum, apply high-pass and low-pass rectangular filters to it, and reconstruct images from its spectrum.

## Dependencies

* Python 3.x
* Numpy
* PIL
* tkinter

## Installing

Install python and libraries specified in the [Dependencies](#Dependencies)

### First option

Download files from `fft_main` in this repo and run `main.py` on code editor or console:
```
python main.py
```
### Second option for Windows

Download files FFT.exe from `file_exe` and run.
FFT.exe created with [Auto PY to EXE](https://pypi.org/project/auto-py-to-exe/)

## Usage

![](img/interface.jpg)

1. Open the image using the button (1).
2. Convert to Fourier spectrum, button (2).
3. Set the filter parameters in the field (3), the filter values are set from 0 to 300.
4. Convert the Fourier spectrum to an image, button (4).
5. Set the brightness and contrast, scroll bars (5).
6. If necessary, you can save the spectrum and the restored image.

## Contact

If you want to contact me you can reach me at <vidmanovaleksei@gmail.com>.

## License

[MIT © Jonas Kruckenberg.](./LICENSE)

## References

* [2D Fourier Transform in Python](https://thepythoncodingbook.com/2021/08/30/2d-fourier-transform-in-python-and-fourier-synthesis-of-images/)
* [Image Processing With the Python Pillow Library](https://realpython.com/image-processing-with-the-python-pillow-library/)
