"""
Class for canvas selection frame

Example (Hello, World):
import tkinter as tk
import frame_canvas
root = tk.Tk()
main_canvas =tk.Canvas(root, width=300, height=300)
main_canvas.grid(row = 0 , column = 0)
root.update_idletasks()
f = frame_canvas.Frame_canvas(main_canvas)
root.mainloop()

"""
from tkinter import *

class Frame_canvas:

    def __init__(self, canvas_m, ent1 = None, ent2= None, ent3= None, ent4= None, lab_f = None ):
        self.main_canvas = canvas_m
        self.x1 = 0
        self.y1 = 0
        self.x2 = 0
        self.y2 = 0
        self.width = self.main_canvas.winfo_width()
        self.height = self.main_canvas.winfo_height()
        self.p_sz = 4
        self.saiz_img_x = self.width
        self.saiz_img_y = self.height
        self.ent1 = ent1
        self.ent2 = ent2
        self.ent3 = ent3
        self.ent4 = ent4
        self.lab_f = lab_f
        param_point = {'fill': "#FFFF00" ,'tags': "point"}
        param_line = { 'fill': '#0033FF',  "width" : 2, 'dash' : (15, 1),'tags': "line" }
        param_rect = {'fill':'','width':0}
        self.line1 = self.main_canvas.create_line(0, 0, 0, 0, **param_line)
        self.line2 = self.main_canvas.create_line(0, 0, 0, 0, **param_line)
        self.line3 = self.main_canvas.create_line(0, 0, 0, 0, **param_line)
        self.line4 = self.main_canvas.create_line(0, 0, 0, 0, **param_line)
        self.point1 = self.main_canvas.create_oval(0, 0, 0, 0, **param_point)
        self.point2 = self.main_canvas.create_oval(0, 0, 0, 0, **param_point)
        self.point3 = self.main_canvas.create_oval(0, 0, 0, 0, **param_point)
        self.point4 = self.main_canvas.create_oval(0, 0, 0, 0, **param_point)
        self.rect1 = self.main_canvas.create_rectangle(0, 0, 0, 0, **param_rect)
        for i in self.main_canvas.find_withtag("point"):
            self.main_canvas.itemconfig(i, state="hidden")
        self.creater()

    def creater(self):
        """"Internal method"""
        self.main_canvas.tag_bind('point', "<Enter>", self.cursor_r)
        self.main_canvas.tag_bind('point', "<Leave>", self.cursor_l)
        self.main_canvas.tag_bind('line', "<Enter>", self.cursor_L_e)
        self.main_canvas.tag_bind('line', "<Leave>", self.cursor_l)
        self.main_canvas.tag_bind(self.rect1, "<Leave>", self.cursor_l)
        self.main_canvas.tag_bind(self.rect1, "<Enter>", self.cursor_R_e)
        self.main_canvas.bind("<ButtonPress-1>", self.entered)

    def set_frame(self, sx1 = 0, sy1 = 0, sx2 = 0, sy2 = 0):
        """"Sets the coordinates of the selection frame"""
        if sx1 < 0: sx1 = 0
        if sx2 < 0: sx2 = 0
        if sy1 < 0: sy1 = 0
        if sy2 < 0: sy2 = 0
        if sx1 > self.height: sx1 = self.height
        if sx2 > self.height: sx2 = self.height
        if sy1 > self.width: sy1 = self.width
        if sy2 > self.width: sy2 = self.width
        self.x1 = int(sx1)
        self.x2 = int(sx2)
        self.y1 = int(sy1)
        self.y2 = int(sy2)
        self.frame_update()

    def get_coords(self):
        """"Gets the coordinates of the selection frame"""
        xt1 = min([self.x1, self.x2])
        xt2 = max([self.x1, self.x2])
        yt1 = min([self.y1, self.y2])
        yt2 = max([self.y1, self.y2])
        if xt1 < 0: xt1 = 0
        if xt2 < 0: xt2 = 0
        if yt1 < 0: yt1 = 0
        if yt2 < 0: yt2 = 0
        if xt1 > self.height: xt1 = self.height
        if xt2 > self.height: xt2 = self.height
        if yt1 > self.width: yt1 = self.width
        if yt2 > self.width: yt2 = self.width
        return [xt1, yt1, xt2, yt2]

    def del_frame(self):
        """"Removes all elements of the selection frame"""
        self.x1 = 0
        self.x2 = 0
        self.y1 = 0
        self.y2 = 0
        self.frame_update()
        self.main_canvas.coords(self.rect1, 0, 0, 0 , 0)
        for i in self.main_canvas.find_withtag("point"):
            self.main_canvas.coords(i, 0, 0, 0, 0)
            self.main_canvas.itemconfig(i, state="hidden")
        for i in self.main_canvas.find_withtag("line"):
            self.main_canvas.coords(i, 0, 0, 0, 0)

    def frame_update(self):
        """"Internal method"""
        xt1 = min(self.x1,self.x2)
        xt2 = max(self.x1,self.x2)
        yt1 = min(self.y1,self.y2)
        yt2 = max(self.y1,self.y2)
        if xt1 < 0: xt1 = 0
        if xt2 < 0: xt2 = 0
        if yt1 < 0: yt1 = 0
        if yt2 < 0: yt2 = 0
        if xt1 > self.height: xt1 = self.width
        if xt2 > self.height: xt2 = self.width
        if yt1 > self.width: yt1 = self.height
        if yt2 > self.width: yt2 = self.height
        xt1 = int(round(xt1*self.saiz_img_x/self.width))
        xt2 = int(round(xt2*self.saiz_img_x/self.width))
        yt1 = int(round(yt1*self.saiz_img_y/self.height))
        yt2 = int(round(yt2*self.saiz_img_y/self.height))
        cord_point = [[self.x1,self.y1],[self.x2, self.y2],
                    [self.x1, self.y2],[self.x2, self.y1]]
        cord_line = [[self.x1,self.y1,self.x2,self.y1],
                        [self.x2,self.y1,self.x2,self.y2],
                        [self.x2,self.y2,self.x1,self.y2],
                        [self.x1,self.y2,self.x1,self.y1]]
        self.main_canvas.coords(self.rect1, self.x1, self.y1, self.x2 , self.y2)
        for i, r in zip(self.main_canvas.find_withtag("line"), cord_line):
            self.main_canvas.coords(i, *r)
        for i, r in zip(self.main_canvas.find_withtag("point"), cord_point):
            self.main_canvas.coords(i, r[0]-self.p_sz, r[1]-self.p_sz, r[0]+self.p_sz, r[1]+self.p_sz)
        if (self.ent1 != None)&(self.ent2 != None)&(self.ent3 != None)&(self.ent4 != None):
            self.ent1.delete(first = 0, last=END)
            self.ent2.delete(first = 0, last=END)
            self.ent3.delete(first = 0, last=END)
            self.ent4.delete(first = 0, last=END)
            self.ent1.insert(0, f"{xt1}")
            self.ent2.insert(0, f"{yt1}")
            self.ent3.insert(0, f"{xt2}")
            self.ent4.insert(0, f"{yt2}")
        if self.lab_f != None:
            self.lab_f ["text"] = f"({xt1}, {yt1});({xt2}, {yt2})"

    def entered(self, event):
        """"Internal method"""
        x1 = event.x
        y1 = event.y
        self.main_canvas.coords(self.rect1, 0, 0, 0 , 0)
        for i in self.main_canvas.find_withtag("point"):
            self.main_canvas.coords(i, 0, 0, 0, 0)
            self.main_canvas.itemconfig(i, state="hidden")
        for i in self.main_canvas.find_withtag("line"):
            self.main_canvas.coords(i, 0, 0, 0, 0)

        def entered3(event):
            self.main_canvas.unbind("<Motion>")

        def entered1(event):
            nonlocal x1
            nonlocal y1
            x2 = event.x
            y2 = event.y
            for i in self.main_canvas.find_withtag("point"):
                self.main_canvas.itemconfig(i, state="normal")

            self.x1 = min(x1,x2)
            self.x2 = max(x1,x2)
            self.y1 = min(y1,y2)
            self.y2 = max(y1,y2)
            self.frame_update()
            self.main_canvas.bind("<ButtonRelease-1>", entered3)

        self.main_canvas.bind("<ButtonRelease-1>", entered3)
        self.main_canvas.bind("<Motion>", entered1) #lambda event: self.my_func(event)

    def cursor_r(self, event):
        """"Internal method"""
        self.main_canvas['cursor'] = 'cross'
        base_x = 0
        base_y = 0
        element_id = event.widget.find_withtag(CURRENT)

        def release_f(event):
            self.main_canvas.bind("<ButtonPress-1>", self.entered)
            self.main_canvas.tag_unbind(element_id, "<Motion>")
            self.main_canvas.tag_unbind(element_id, "<ButtonPress-1>")

        def h_w_frame(event):
            nonlocal base_x
            nonlocal base_y
            dx = 0
            dy = 0
            frame_cord =  self.main_canvas.coords(self.rect1)
            dx = base_x - event.x
            dy = base_y - event.y
            x_max = min(frame_cord[::2])
            y_max = min(frame_cord[1::2])
            elemt_coord_x, elemt_coord_y = [x - self.p_sz for x in self.main_canvas.coords(element_id)[0:2]]
            if elemt_coord_x <= x_max:
                self.x1 = self.x1 - dx
            else:
                self.x2 = self.x2 - dx
            if elemt_coord_y <= y_max:
                self.y1 = self.y1 - dy
            else:
                self.y2 = self.y2 - dy
            base_x = event.x
            base_y = event.y
            self.frame_update()
            self.main_canvas.tag_bind(element_id, "<ButtonRelease-1>", release_f)

        def cursor_line(event):
            self.main_canvas.unbind("<ButtonPress-1>")
            nonlocal base_x
            nonlocal base_y
            base_x = event.x
            base_y = event.y
            self.main_canvas.tag_bind(element_id, "<ButtonRelease-1>", release_f)
            self.main_canvas.tag_bind(element_id, "<Motion>", h_w_frame)

        self.main_canvas.tag_bind(element_id, "<ButtonPress-1>", cursor_line)

    def cursor_l(self, event):
        """"Internal method"""
        self.main_canvas['cursor'] = 'arrow'

    def cursor_L_e(self, event):
        """"Internal method"""
        i = self.main_canvas.find_withtag("line")
        L_cursor = ('sb_v_double_arrow', 'sb_h_double_arrow')
        base_x = 0
        base_y = 0
        element_id = event.widget.find_withtag(CURRENT)
        elemt_coord = self.main_canvas.coords(element_id)
        if elemt_coord[0] == elemt_coord[2]:
            self.main_canvas['cursor'] = L_cursor[1]
        if elemt_coord[1] == elemt_coord[3]:
            self.main_canvas['cursor'] = L_cursor[0]

        def release_f(event):
            self.main_canvas.bind("<ButtonPress-1>", self.entered)
            self.main_canvas.tag_unbind(element_id, "<Motion>")
            self.main_canvas.tag_unbind(element_id, "<ButtonPress-1>")

        def release_mov(event):
            nonlocal base_x
            nonlocal base_y
            frame_cord =  self.main_canvas.coords(self.rect1)
            dx = base_x - event.x
            dy = base_y - event.y
            x_max = max(frame_cord[::2])
            y_max = max(frame_cord[1::2])
            elemt_coord = self.main_canvas.coords(element_id)

            if elemt_coord[0] == elemt_coord[2]:
                if elemt_coord[0] >= x_max:
                    self.x2 = self.x2 - dx
                else:
                    self.x1 = self.x1 - dx
            if elemt_coord[1] == elemt_coord[3]:
                if elemt_coord[1] >= y_max:
                    self.y2 = self.y2 - dy
                else:
                    self.y1 = self.y1 - dy
            base_x = event.x
            base_y = event.y
            self.frame_update()
            self.main_canvas.tag_bind(element_id, "<ButtonRelease-1>", release_f)

        def cursor_line(event):
            self.main_canvas.unbind("<ButtonPress-1>")
            nonlocal base_x
            nonlocal base_y
            base_x = event.x
            base_y = event.y
            self.main_canvas.tag_bind(element_id, "<ButtonRelease-1>", release_f)
            self.main_canvas.tag_bind(element_id, "<Motion>", release_mov)

        self.main_canvas.tag_bind(element_id, "<ButtonPress-1>", cursor_line)

    def cursor_R_e(self, event):
        """"Internal method"""
        self.main_canvas['cursor'] = 'fleur'
        base_x = 0
        base_y = 0

        def drag2(event):
            self.main_canvas.bind("<ButtonPress-1>", self.entered)
            self.main_canvas.tag_unbind(self.rect1, "<Motion>")

        def drag3(event):
            nonlocal base_x
            nonlocal base_y
            dx = 0
            dy = 0
            dx = base_x - event.x
            dy = base_y - event.y
            base_x = event.x
            base_y = event.y
            self.x1 = self.x1 - dx
            self.x2 = self.x2 - dx
            self.y1 = self.y1 - dy
            self.y2 = self.y2 - dy
            if self.x1 < 0 or self.x1 > self.width or self.x2 < 0 or self.x2 > self.width:
                self.x1 = self.x1 + dx
                self.x2 = self.x2 + dx
            if self.y1 < 0 or self.y1 > self.height or self.y2 < 0 or self.y2 > self.height:
                self.y1 = self.y1 + dy
                self.y2 = self.y2 + dy
            self.frame_update()
            self.main_canvas.tag_bind(self.rect1, "<ButtonRelease-1>", drag2)

        def drag1(event):
            self.main_canvas.unbind("<ButtonPress-1>")
            nonlocal base_x
            nonlocal base_y
            base_x = event.x
            base_y = event.y
            self.main_canvas.tag_bind(self.rect1, "<ButtonRelease-1>", drag2)
            self.main_canvas.tag_bind(self.rect1, "<Motion>", drag3)

        self.main_canvas.tag_bind(self.rect1, "<ButtonPress-1>", drag1)
