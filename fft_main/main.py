import numpy as np
import os
from tkinter import *
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageOps, ImageDraw, ImageEnhance
import fft
import frame_canvas

def fft_gui():
    """Main loop"""
    image_file = None
    vp_image1 = None
    img_scale = None
    fft_img1 = None
    f1 = None
    s_i = None
    recon_img = None
    vp_image2 = None
    img_ifft_scale = None
    img_main_canv = None
    img_ifft_canv = None
    filter_array = None
    factor1_b = 1.0
    factor1_c = 1.0
    factor2_b = 1.0
    factor2_c = 1.0

    def on_closing(event=None):
        """Program close window"""
        if  messagebox.askyesno("EXIT", "Do you want to exit the program?"):
            root.destroy()

    def open_img():
        """Image opening window"""
        nonlocal image_file
        nonlocal img_scale
        defaultextension=[("Image files", "*.png;*.jpg;*.jpeg;*.gif;*.bmp")]
        filepath = filedialog.askopenfilename(title="Open Image", initialdir= os.getcwd(),
                                            defaultextension=defaultextension)
        if filepath != '':
            image_file = Image.open(filepath)
            if img_scale is not None:
                orig_Img_canvas.delete('all')
            img_scale = ImageOps.contain(image_file,
                                        (orig_Img_canvas.winfo_width(),
                                        orig_Img_canvas.winfo_height()),
                                        method=Image.NEAREST)
            vp_image = ImageTk.PhotoImage(img_scale)
            orig_Img_canvas.create_image(int(orig_Img_canvas.winfo_width()/2),
                                         int(orig_Img_canvas.winfo_height()/2),
                                         anchor=CENTER, image=vp_image)
            orig_Img_canvas.image = vp_image

    def FFT_img():
        """Direct Fourier Transform"""
        nonlocal image_file
        nonlocal img_scale
        nonlocal fft_img1
        nonlocal f1
        nonlocal img_main_canv
        nonlocal factor1_b
        nonlocal factor1_c
        nonlocal factor2_b
        nonlocal factor2_c
        nonlocal filter_array
        if image_file is not None:
            fft_img1 = fft.calculate_2dft(image_file)
            P_out = np.log(abs(fft_img1) + 1)
            P_out = P_out.astype(np.uint8)
            root.update_idletasks()
            P_out1 = Image.fromarray(P_out)
            P_out1 = ImageOps.autocontrast(P_out1, cutoff=0, ignore = 0)
            img_scale = ImageOps.contain(P_out1, (main_canvas.winfo_width(),
                                            main_canvas.winfo_height()), method=Image.BICUBIC)
            vp_image1 = ImageTk.PhotoImage(img_scale)
            if img_main_canv is None:
                f1 = frame_canvas.Frame_canvas(main_canvas, ent_x1, ent_y1, ent_x2, ent_y2)
                f1.saiz_img_x = P_out.shape[0]
                f1.saiz_img_y = P_out.shape[1]
                img_main_canv = main_canvas.create_image(int(main_canvas.winfo_width()/2),
                                                int(main_canvas.winfo_height()/2),
                                                anchor=CENTER, image=vp_image1)
            else:
                f1.del_frame()
                f1.saiz_img_x = P_out.shape[0]
                f1.saiz_img_y = P_out.shape[1]
                main_canvas.delete(img_main_canv)
                img_main_canv = main_canvas.create_image(int(main_canvas.winfo_width()/2),
                                int(main_canvas.winfo_height()/2),
                                anchor=CENTER, image=vp_image1)
                ent_hi.delete(first = 0, last=END)
                ent_low.delete(first = 0, last=END)
                ent_hi.insert(0, f"{0}")
                ent_low.insert(0, f"{300}")
                factor1_b = 1.0
                factor1_c = 1.0
                factor2_b = 1.0
                factor2_c = 1.0
                filter_array = None
                scale_Brt_ftt.set(50)
                scale_Contr_ftt.set(50)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def IFFT_img():
        """Inverse Fourier Transform"""
        nonlocal fft_img1
        nonlocal recon_img
        nonlocal vp_image2
        nonlocal img_ifft_scale
        nonlocal img_ifft_canv
        nonlocal filter_array
        nonlocal image_file
        x_centr = int(round(ifft_Img_canvas.winfo_width()/2))
        y_centr = int(round(ifft_Img_canvas.winfo_height()/2))
        if fft_img1 is not None:
            scale_Brt_iftt.set(50)
            scale_Contr_iftt.set(50)
            if filter_array is not None:
                fft_img1[filter_array] = 1
            ifft_real_img1 = fft.calculate_2dift(fft_img1, image_file.size)
            ifft_real_img1 = abs(ifft_real_img1).astype(np.uint8)
            recon_img = Image.fromarray(ifft_real_img1)
            root.update_idletasks()
            img_ifft_scale = ImageOps.contain(recon_img,
                                            (x_centr*2, y_centr*2),
                                            method=Image.BICUBIC)
            vp_image2 = ImageTk.PhotoImage(img_ifft_scale)
            if img_ifft_canv is None:
                img_ifft_canv = ifft_Img_canvas.create_image(x_centr, y_centr,
                                                            anchor=CENTER, image=vp_image2)
            else:
                ifft_Img_canvas.delete(img_ifft_canv)
                img_ifft_canv = ifft_Img_canvas.create_image(x_centr, y_centr,
                                                            anchor=CENTER, image=vp_image2)
            ifft_Img_canvas.image = vp_image2

    def set_crd():
        """Setting the coordinates of the selection frame"""
        if fft_img1 is not None:
            in_x1 = 0
            in_x2 = 0
            in_y1 = 0
            in_y2 = 0
            if ent_x1.get().isdigit():
                in_x1 = int(ent_x1.get())
            if ent_x2.get().isdigit():
                in_x2 = int(ent_x2.get())
            if ent_y1.get().isdigit():
                in_y1 = int(ent_y1.get())
            if ent_y2.get().isdigit():
                in_y2 = int(ent_y2.get())
            xt1 = int(round(min(in_x1,in_x2) / (f1.saiz_img_x/main_canvas.winfo_width())))
            xt2 = int(round(max(in_x1,in_x2) / (f1.saiz_img_x/main_canvas.winfo_width())))
            yt1 = int(round(min(in_y1,in_y2) / (f1.saiz_img_y/main_canvas.winfo_height())))
            yt2 = int(round(max(in_y1,in_y2) / (f1.saiz_img_y/main_canvas.winfo_height())))
            if xt1 > main_canvas.winfo_width(): xt1 = main_canvas.winfo_width()
            if xt2 >main_canvas.winfo_width(): xt2 = main_canvas.winfo_width()
            if yt1 > main_canvas.winfo_height(): yt1 =main_canvas.winfo_height()
            if yt2 > main_canvas.winfo_height(): yt2 = main_canvas.winfo_height()
            f1.set_frame(xt1, yt1, xt2, yt2)

    def filter1():
        """Setting the high-pass filter"""
        nonlocal fft_img1
        nonlocal vp_image1
        nonlocal img_scale
        nonlocal img_main_canv
        nonlocal filter_array
        if fft_img1 is not None:
            scale_Brt_ftt.set(50)
            scale_Contr_ftt.set(50)
            value_mask = (True, True,True)
            f_z = (150,150,150)
            if filter_array is None:
                filter_array = np.zeros_like(fft_img1, dtype=bool)
            if ent_hi.get().isdigit():
                r_hi = int(ent_hi.get())
                if r_hi < 0: r_hi = 0
                if r_hi > 300: r_hi = 300
            else: r_hi = 0
            ent_hi.delete(first = 0, last=END)
            ent_hi.insert(0, f"{r_hi}")
            s_s_in = int(round((r_hi*2**0.5)/2))
            s_img = fft_img1.shape[0]
            centr_img = int(s_img/2)
            leng_img = int(centr_img * 2**0.5)
            k_scale = leng_img/300
            delt_row = int(r_hi*k_scale)
            s_s_in_row = int(s_s_in*k_scale)
            filter_array[centr_img-s_s_in_row:centr_img+s_s_in_row,
                    centr_img-s_s_in_row:centr_img+s_s_in_row] = value_mask
            for x in range(centr_img -delt_row -2 , centr_img - s_s_in_row +2):
                for y in range(centr_img - delt_row, centr_img +delt_row+2):
                    if (((x-centr_img)** 2 + (y-centr_img)**2)**0.5 ) <= delt_row:
                        if x < 1 or x > s_img-1 or y < 1 or y > s_img-1:
                            continue
                        else:
                            filter_array[x, y, :] = value_mask
                            filter_array[2*centr_img - x , y , :] = value_mask
                            filter_array[y, 2*centr_img-x, :] = value_mask
                            filter_array[2*centr_img-y, x, :] = value_mask
            draw = ImageDraw.Draw(img_scale)
            pix = img_scale.load()
            r_hi = int(round(r_hi*1.414))
            x_centr_ell = int(round(main_canvas.winfo_width()/2))
            y_center_ell = int(round(main_canvas.winfo_height()/2))
            draw.ellipse(( x_centr_ell - r_hi/2, y_center_ell -r_hi/2,
                            x_centr_ell +r_hi/2, y_center_ell + r_hi/2),
                            fill=f_z, outline=f_z)
            vp_image1 = ImageTk.PhotoImage(img_scale)
            main_canvas.delete(img_main_canv)
            img_main_canv = main_canvas.create_image(x_centr_ell, y_center_ell,
                                                    anchor=CENTER, image=vp_image1)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def filter2():
        """Setting the low-pass filter"""
        nonlocal fft_img1
        nonlocal vp_image1
        nonlocal img_scale
        nonlocal img_main_canv
        nonlocal filter_array
        x_centr_ell = int(round(main_canvas.winfo_width()/2))
        y_center_ell = int(round(main_canvas.winfo_height()/2))
        if fft_img1 is not None:
            scale_Brt_ftt.set(50)
            scale_Contr_ftt.set(50)
            value_zero = (1, 1, 1)
            value_mask = (True, True,True)
            f_z = (150,150,150)
            if filter_array is None:
                filter_array = np.zeros_like(fft_img1, dtype=bool)
            max_diag = main_canvas.winfo_width()
            h_max_d = int(round(max_diag/2))
            if ent_low.get().isdigit():
                r_low = int(ent_low.get())
                if r_low > max_diag: r_low = max_diag
                if r_low < 0: r_low = 0
            else: r_low = 300
            ent_low.delete(first = 0, last=END)
            ent_low.insert(0, f"{r_low}")
            s_s_in = int(round((r_low*2**0.5)/2))
            s_img = fft_img1.shape[0]
            centr_img = int(s_img/2)
            leng_img = int(centr_img * 2**0.5)
            k_scale = leng_img/max_diag
            R_row = int(round(r_low*k_scale))
            s_s_in_row = int(s_s_in*k_scale)
            delt_row = R_row
            if R_row > centr_img:
                delt_row = centr_img
            filter_array[0:centr_img-delt_row, :] = value_mask
            filter_array[centr_img+delt_row:s_img -1,:] = value_mask
            filter_array[centr_img-delt_row:centr_img+delt_row,
                                        0:centr_img-delt_row] = value_mask
            filter_array[centr_img-delt_row:centr_img+delt_row,
                                    centr_img+delt_row:s_img -1] = value_mask
            for x in range(centr_img -R_row -2 , centr_img - s_s_in_row +2):
                for y in range(centr_img - R_row, centr_img +R_row+2):
                    if (((x-centr_img)** 2 + (y-centr_img)**2)**0.5 ) >= R_row:
                        if x < 1 or x > s_img-1 or y < 1 or y > s_img-1:
                            continue
                        else:
                            filter_array[x, y, :] = value_mask
                            filter_array[2*centr_img - x , y , :] = value_mask
                            filter_array[y, 2*centr_img-x, :] = value_mask
                            filter_array[2*centr_img-y, x, :] = value_mask
            draw = ImageDraw.Draw(img_scale)
            pix = img_scale.load()
            r_low_l = int(round(r_low*1.414))
            if r_low_l <= 0: r_low_l = 0
            if r_low_l < max_diag - 1:
                draw.rectangle((0, 0, max_diag-1, (h_max_d-1) - round(r_low_l/2)),
                                    fill=f_z, outline=f_z)
                draw.rectangle((0, (h_max_d-1) + round(r_low_l/2)+2, max_diag - 1, max_diag - 1),
                                    fill=f_z, outline=f_z)
                draw.rectangle((0, (h_max_d-1) - round(r_low_l/2), (h_max_d-1) - round(r_low_l/2),
                                    h_max_d + round(r_low_l/2)), fill=f_z, outline=f_z)
                draw.rectangle(((h_max_d-1) + round(r_low_l/2)+2, (h_max_d-1) - round(r_low_l/2),
                                max_diag - 1 ,h_max_d + round(r_low_l/2)), fill=f_z, outline=f_z)
            r_low_l = int(round(r_low/1.414))
            s_in_r = int(round((r_low_l)/1.414))
            for x in range(h_max_d -r_low_l -2 , h_max_d - s_in_r +2):
                for y in range(h_max_d - r_low_l, h_max_d +r_low_l+2):
                    if (((x-h_max_d)** 2 + (y-h_max_d)**2)**0.5 ) >= r_low_l:
                        if x < 1 or x > max_diag-1 or y < 1 or y > max_diag-1:
                            continue
                        else:
                            draw.point((x, y), fill=f_z )
                            draw.point((max_diag - x, y), fill=f_z )
                            draw.point((y, max_diag - x), fill=f_z )
                            draw.point((max_diag - y, x), fill=f_z )
            vp_image1 = ImageTk.PhotoImage(img_scale)
            main_canvas.delete(img_main_canv)
            img_main_canv = main_canvas.create_image(x_centr_ell, y_center_ell,
                                                     anchor=CENTER, image=vp_image1)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def filter3():
        """Setting a filter with a selection frame"""
        nonlocal fft_img1
        nonlocal vp_image1
        nonlocal img_scale
        nonlocal img_main_canv
        nonlocal filter_array
        x_centr = int(round(main_canvas.winfo_width()/2))
        y_centr = int(round(main_canvas.winfo_height()/2))
        if fft_img1 is not None:
            scale_Brt_ftt.set(50)
            scale_Contr_ftt.set(50)
            value_mask = (True, True,True)
            f_z = (150,150,150)
            if filter_array is None:
                filter_array = np.zeros_like(fft_img1, dtype=bool)
            xf1 = int(ent_x1.get())
            xf2 = int(ent_x2.get())
            yf1 = int(ent_y1.get())
            yf2 = int(ent_y2.get())
            xt1 = f1.x1
            xt2 = f1.x2
            yt1 = f1.y1
            yt2 = f1.y2
            filter_array[yf1:yf2, xf1:xf2] = value_mask
            draw = ImageDraw.Draw(img_scale)
            pix = img_scale.load()
            draw.rectangle([f1.x1, f1.y1, f1.x2, f1.y2],
                                        fill=f_z, outline=f_z)
            vp_image1 = ImageTk.PhotoImage(img_scale)
            main_canvas.delete(img_main_canv)
            img_main_canv = main_canvas.create_image(x_centr, y_centr,
                                        anchor=CENTER, image=vp_image1)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def contrast1(newVal):
        """Setting the contrast of the spectrum image"""
        nonlocal img_scale
        nonlocal vp_image1
        nonlocal factor1_c
        nonlocal factor1_b
        nonlocal img_main_canv
        x_centr = int(round(main_canvas.winfo_width()/2))
        y_centr = int(round(main_canvas.winfo_height()/2))
        if img_main_canv is not None:
            if float(newVal) <= 50:
                factor1_c = float(newVal)/50
            if float(newVal) > 50:
                factor1_c = 0.1*float(newVal) - 4
            img_scale1 = ImageEnhance.Contrast(img_scale).enhance(factor1_c)
            img_scale1 = ImageEnhance.Brightness(img_scale1).enhance(factor1_b)
            vp_image1 = ImageTk.PhotoImage(img_scale1)
            main_canvas.delete(img_main_canv)
            img_main_canv = main_canvas.create_image(x_centr, y_centr, anchor=CENTER, image=vp_image1)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def contrast2(newVal):
        """Setting the contrast of the restored image"""
        nonlocal img_ifft_scale
        nonlocal vp_image2
        nonlocal factor2_c
        nonlocal factor2_b
        nonlocal img_ifft_canv
        x_centr = int(round(ifft_Img_canvas.winfo_width()/2))
        y_centr = int(round(ifft_Img_canvas.winfo_height()/2))
        if img_ifft_scale is not None:
            if float(newVal) <= 50:
                factor2_c = float(newVal)/50
            if float(newVal) > 50:
                factor2_c = 0.38*float(newVal) - 18
            img_ifft_scale1 = ImageEnhance.Contrast(img_ifft_scale).enhance(factor2_c)
            img_ifft_scale1 = ImageEnhance.Brightness(img_ifft_scale1).enhance(factor2_b)
            vp_image2 = ImageTk.PhotoImage(img_ifft_scale1)
            ifft_Img_canvas.delete(img_ifft_canv)
            img_ifft_canv = ifft_Img_canvas.create_image(x_centr, y_centr,
                                            anchor=CENTER, image=vp_image2)
            ifft_Img_canvas.image = vp_image2

    def bright1(newVal):
        """Setting the brightness of the spectrum image"""
        nonlocal img_scale
        nonlocal vp_image1
        nonlocal factor1_c
        nonlocal factor1_b
        nonlocal img_main_canv
        x_centr = int(round(main_canvas.winfo_width()/2))
        y_centr = int(round(main_canvas.winfo_height()/2))
        if img_main_canv is not None:
            if float(newVal) <= 50:
                factor1_b = float(newVal)/50
            if float(newVal) > 50:
                factor1_b = 0.04*float(newVal) - 1
            img_scale1 = ImageEnhance.Brightness(img_scale).enhance(factor1_b)
            img_scale1 = ImageEnhance.Contrast(img_scale1).enhance(factor1_c)
            vp_image1 = ImageTk.PhotoImage(img_scale1)
            main_canvas.delete(img_main_canv)
            img_main_canv = main_canvas.create_image(x_centr, y_centr, anchor=CENTER, image=vp_image1)
            main_canvas.image = vp_image1
            main_canvas.tag_lower(img_main_canv)

    def bright2(newVal):
        """Setting the brightness of the restored image"""
        nonlocal img_ifft_scale
        nonlocal vp_image2
        nonlocal factor2_c
        nonlocal factor2_b
        nonlocal img_ifft_canv
        x_centr = int(round(ifft_Img_canvas.winfo_width()/2))
        y_centr = int(round(ifft_Img_canvas.winfo_height()/2))
        if img_ifft_scale is not None:
            if float(newVal) <= 50:
                factor2_b = float(newVal)/50
            if float(newVal) > 50:
                factor2_b = 0.1*float(newVal) - 4
            img_ifft_scale1 = ImageEnhance.Brightness(img_ifft_scale).enhance(factor2_b)
            img_ifft_scale1 = ImageEnhance.Contrast(img_ifft_scale1).enhance(factor2_c)
            vp_image2 = ImageTk.PhotoImage(img_ifft_scale1)
            ifft_Img_canvas.delete(img_ifft_canv)
            img_ifft_canv = ifft_Img_canvas.create_image(x_centr, y_centr, anchor=CENTER,
                                                        image=vp_image2)
            ifft_Img_canvas.image = vp_image2

    def save_fft():
        """Saving the spectrum image"""
        nonlocal fft_img1
        nonlocal factor1_c
        nonlocal factor1_b
        nonlocal filter_array
        if fft_img1 is not None:
            img_out = np.log(abs(fft_img1) + 1).astype(np.uint8)
            img_out = Image.fromarray(img_out)
            img_out = ImageOps.autocontrast(img_out, cutoff=0, ignore = 0)
            if filter_array is not None:
                img_out = np.asarray(img_out.convert('RGB')).copy()
                img_out[filter_array] = 150
                img_out = Image.fromarray(img_out)
            img_out = ImageEnhance.Brightness(img_out).enhance(factor1_b)
            img_out = ImageEnhance.Contrast(img_out).enhance(factor1_c)
            filetypes = (('JPEG files', '*.jpg'),
                            ('PNG files', '*.png'))
            filepath = filedialog.asksaveasfilename(title="Save Image",
                        initialdir= os.getcwd(), defaultextension=".jpg", filetypes = filetypes)
            if filepath != "":
                img_out.save(filepath)

    def save_ifft():
        """Saving the restored image"""
        nonlocal recon_img
        nonlocal factor2_c
        nonlocal factor2_b
        if recon_img is not None:
            img_out = ImageEnhance.Brightness(recon_img).enhance(factor2_b)
            img_out = ImageEnhance.Contrast(img_out).enhance(factor2_c)
            filetypes = (('JPEG files', '*.jpg'),
                            ('PNG files', '*.png'))
            filepath = filedialog.asksaveasfilename(title="Save Image",
                        initialdir= os.getcwd(), defaultextension=".jpg", filetypes = filetypes)
            if filepath != "":
                img_out.save(filepath)

    def on_resize(event):
        """Processing resizing of the main window"""
        if event.widget.winfo_height() < 570:
            v_scrollbar.grid(row = 0 , column = 1, sticky = "ns" )
            box_canvas.configure(yscrollcommand=v_scrollbar.set)
        else:
            v_scrollbar.grid_forget()
            box_canvas.configure(yscrollcommand=None)
        if event.widget.winfo_width() < 1140:
            h_scrollbar.grid(row = 1 , column = 0, sticky = "ew" )
            box_canvas.configure(xscrollcommand=h_scrollbar.set)
        else:
            h_scrollbar.grid_forget()
            box_canvas.configure(xscrollcommand=None)

    root = Tk()
    root.geometry("1140x570")
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.title("FFT Image")
    box_canvas = Canvas(root, width=1140, height=570, scrollregion=(0, 0, 1140, 570))
    v_scrollbar = ttk.Scrollbar(root, orient="vertical", command=box_canvas.yview)
    h_scrollbar = ttk.Scrollbar(root, orient="horizontal", command=box_canvas.xview)
    box_canvas.grid(row = 0 , column = 0, sticky = "nsew" )
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    main_frame = ttk.Frame(box_canvas, borderwidth=0, padding=[5, 5])
    box_canvas.create_window((0, 0), window=main_frame, anchor="nw")
    box_canvas.bind("<Configure>", on_resize)
    frame1 = ttk.Frame(main_frame,borderwidth=1, relief=SOLID, padding=[1, 1])
    frame2 = ttk.Frame(main_frame,borderwidth=1, relief=SOLID, padding=[1, 1])
    frame3 = ttk.Frame(main_frame,borderwidth=1, relief=SOLID, padding=[1, 1])
    frame1.grid(row = 0 , column = 0, sticky = NS )
    frame2.grid(row = 0 , column = 2, sticky = NS)
    frame3.grid(row = 0 , column = 4, sticky = NS)
    btn_Ftt = ttk.Button(main_frame,text="FFT >>>", width=5, command = FFT_img)
    btn_Ifft = ttk.Button(main_frame,text="IFFT >>>", width=5, command = IFFT_img)
    btn_Ftt.grid(row = 0 , column = 1)
    btn_Ifft.grid(row = 0 , column = 3)
    # frame1 original image
    lab_Open = ttk.Label(frame1,text="Original Image")
    orig_Img_canvas =Canvas(frame1, bd = 5, borderwidth = 5, width=350, height=400)
    btn_Open = ttk.Button(frame1,text="Open Image", command = open_img)
    lab_Open.grid(row = 0 , column = 0, sticky = NS,padx = 10, pady = 15)
    orig_Img_canvas.grid(row = 3 , column = 0, sticky = N)
    btn_Open.grid(row = 4 , column = 0, sticky = S)
    # frame2 Fourier image
    scale_Brt_ftt = ttk.Scale(frame2, orient="horizontal", length=100, from_=1.0,
                             to=100.0, value=50, command = bright1)
    scale_Contr_ftt = ttk.Scale(frame2, orient="horizontal", length=100, from_=0.0,
                                 to=100.0, value=50, command = contrast1)
    lab_Brt1 = ttk.Label(frame2,text="Bright")
    lab_Contr1 = ttk.Label(frame2,text="Contrast")
    main_canvas =Canvas(frame2, bd = 0, borderwidth = 0, width=300, height=300, highlightthickness=0)
    lab_fft = ttk.Label(frame2,text="FFT Image")
    btn_Save_fft = ttk.Button(frame2,text="Save FFT", command = save_fft)
    frame_filter = ttk.Frame(frame2,borderwidth=1, relief=SOLID, padding=[5, 5])
    scale_Brt_ftt.grid(row = 0 , column = 0, sticky = E)
    scale_Contr_ftt.grid(row = 1 , column = 0, sticky = E)
    lab_Brt1.grid(row = 0 , column = 1, sticky = W)
    lab_Contr1.grid(row = 1 , column = 1, sticky = W)
    main_canvas.grid(row = 2 , column = 0, columnspan =2)
    lab_fft.grid(row = 3 , column = 0, columnspan =2, sticky = NS)
    btn_Save_fft.grid(row = 5 , column = 0, columnspan =2)
    frame_filter.grid(row = 6 , column = 0, columnspan =2, sticky = NSEW)
    ## filter_frame
    for c in range(6): frame_filter.columnconfigure(index=c, weight=1)
    for c in range(1,4): frame_filter.columnconfigure(index=c, weight=1)
    lab_filter1 = ttk.Label(frame_filter,text="HiPass")
    lab_filter2 = ttk.Label(frame_filter,text="LowPass")
    lab_filter3 = ttk.Label(frame_filter,text="Custom")
    lab_coordinats = ttk.Label(frame_filter,text="   x1             y1           x2            y2")
    btn_Set1 = ttk.Button(frame_filter,text="Set", width = 5, command = filter1)
    btn_Set2 = ttk.Button(frame_filter,text="Set", width = 5, command = filter2)
    btn_Set3 = ttk.Button(frame_filter,text="Set", width = 5, command = filter3)
    btn_Set_coord = ttk.Button(frame_filter,text="Set Coordinat", command = set_crd)
    ent_hi = ttk.Entry(frame_filter, width = 20)
    ent_low = ttk.Entry(frame_filter, width = 20)
    ent_x1 = ttk.Entry(frame_filter, width = 5)
    ent_y1 = ttk.Entry(frame_filter, width = 5)
    ent_x2 = ttk.Entry(frame_filter, width = 5)
    ent_y2 = ttk.Entry(frame_filter, width = 5)
    ent_hi.insert(0, f"{0}")
    ent_low.insert(0, f"{300}")
    ent_x1.insert(0, f"{0}")
    ent_y1.insert(0, f"{0}")
    ent_x2.insert(0, f"{0}")
    ent_y2.insert(0, f"{0}")
    lab_filter1.grid(row = 0 , column = 0, sticky = W)
    lab_filter2.grid(row = 1 , column = 0, sticky = W)
    lab_filter3.grid(row = 2 , column = 0, sticky = W)
    lab_coordinats.grid(row = 3 , column = 1, columnspan = 4, sticky = W)
    ent_hi.grid(row = 0 , column = 1, columnspan = 4, sticky = W)
    ent_low.grid(row = 1 , column = 1, columnspan = 4, sticky = W)
    ent_x1.grid(row = 2 , column = 1, sticky = W)
    ent_y1.grid(row = 2 , column = 2, sticky = W)
    ent_x2.grid(row = 2 , column = 3, sticky = W)
    ent_y2.grid(row = 2 , column = 4, sticky = W)
    btn_Set1.grid(row = 0 , column = 5, sticky = E)
    btn_Set2.grid(row = 1 , column = 5, sticky = E)
    btn_Set3.grid(row = 2 , column = 5, sticky = E)
    btn_Set_coord.grid(row = 4 , column = 1, columnspan = 4, sticky = S)
    # frame3 reconstructed Fourier image
    scale_Brt_iftt = ttk.Scale(frame3, orient=HORIZONTAL, length=100, from_=0.0,
                                 to=100.0, value=50, command = bright2)
    scale_Contr_iftt = ttk.Scale(frame3, orient=HORIZONTAL, length=100, from_=0.0,
                                 to=100.0, value=50, command = contrast2)
    lab_Brt = ttk.Label(frame3,text="Bright")
    lab_Contr = ttk.Label(frame3,text="Contrast")
    ifft_Img_canvas =Canvas(frame3, bd = 5, borderwidth = 5, width=350, height=400)
    lab_ifft = ttk.Label(frame3,text="Reconstructed Image")
    btn_Save = ttk.Button(frame3,text="Save", command = save_ifft)
    scale_Brt_iftt.grid(row = 0 , column = 0, sticky = E, ipadx=2, ipady=2)
    scale_Contr_iftt.grid(row = 1 , column = 0, sticky = E, ipadx=2, ipady=2)
    lab_Brt.grid(row = 0 , column = 1, sticky = W, ipadx=2, ipady=2)
    lab_Contr.grid(row = 1 , column = 1, sticky = W, ipadx=2, ipady=2)
    ifft_Img_canvas.grid(row = 2 , column = 0, columnspan =2, sticky = NS, ipadx=5, ipady=5)
    lab_ifft.grid(row = 3 , column = 0,columnspan =2, sticky = NS, ipadx=10, ipady=5)
    btn_Save.grid(row = 4 , column = 0,columnspan =2, sticky = NS)
    root.update_idletasks()
    root.mainloop()

if __name__ == "__main__":
    fft_gui()
