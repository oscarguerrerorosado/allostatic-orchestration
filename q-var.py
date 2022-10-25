#!/usr/bin/env python3
from attractor import Attractor
import matplotlib.pyplot as plt
import numpy as np
import random
import math
import csv

plots = False
Group_simulations=True
episodes = 35000
num_simulations=20
simulation = 0

complex_gradient = False

arenaX = [0,200]
arenaY = [0,200]
arena_limit = 6

thetaList = []
theta = 90

nav_noise = 5
wheel_w = 15

if complex_gradient == True:
    dV_arousal = 1
else:
    dV_arousal = 0
dV_security = 1

security_intensity_list=[]
arousal_intensity_list=[]
aVarousal_list = []
aVsecurity_list = []
dVarousal_list = []
dVsecurity_list = []
aroIntensity_list = []
secIntensity_list = []
TFarousal_list = []
TFsecurity_list = []

if plots == True:
    plt.ion()
    plt.style.use('seaborn')
    fig1, ax1 = plt.subplots(1, 2,figsize=(8,4))
    fig2, ax2 = plt.subplots(2, 1,figsize=(15,5))
    fig2.tight_layout(pad=2.0)


class Allostasis_2010():
    def kde_quartic(self,d,h):
        dn=d/h
        P=(15/16)*(1-dn**2)**2
        return P

    def conv(self, ang):
        x = np.cos(np.radians(ang)) 
        y = np.sin(np.radians(ang)) 
        return x , y

    def __init__(self):
        self.attractor = Attractor()
        self.robot_x = [random.randint(10,190)]
        self.robot_y = [random.randint(10,190)]
        self.create_arousal_gradient()
        self.create_security_gradient()
        self.build_gradients()
        if complex_gradient == True:
            self.aVhomeo_arousal = 1
        else:
            self.aVhomeo_arousal = 0
        self.aVhomeo_security = 1


    def create_arousal_gradient(self):
        #POINT DATASET
        x= [arenaX[1] / 2]
        y= [arenaY[1] / 2]
        #DEFINE GRID SIZE AND RADIUS(h)
        grid_size=1
        h=100
        #CONSTRUCT GRID
        x_grid=np.arange(arenaX[0],arenaX[1],grid_size)
        y_grid=np.arange(arenaY[0],arenaY[1],grid_size)
        self.x_mesh_arousal,self.y_mesh_arousal=np.meshgrid(x_grid,y_grid)
        #GRID CENTER POINT
        xc=self.x_mesh_arousal+(grid_size/2)
        yc=self.y_mesh_arousal+(grid_size/2)
        #PROCESSING
        for j in range(len(xc)):
            intensity_row=[]
            for k in range(len(xc[0])):
                kde_value_list=[]
                for i in range(len(x)):
                    #CALCULATE DISTANCE
                    d=math.sqrt((xc[j][k]-x[i])**2+(yc[j][k]-y[i])**2) 
                    if d<=h:
                        p=self.kde_quartic(d,h)
                    else:
                        p=0
                    kde_value_list.append(p)
                #SUM ALL INTENSITY VALUE
                p_total=sum(kde_value_list)
                intensity_row.append(p_total)
            arousal_intensity_list.append(intensity_row)

    def create_security_gradient(self):
        global arousal_intensity_list, security_intensity_list
        if complex_gradient == True:
            #POINTS DATASET
            center_x = (arenaX[1]/2)
            center_y = (arenaY[1]/2)
            h=100
            step=15

            x=[center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5,
            center_x - step*5, center_x - step*4, center_x - step*3, center_x - step*2, center_x - step, center_x, center_x + step, center_x + step*2, center_x + step*3, center_x + step*4, center_x + step*5]

            y=[center_y + step*5, center_y + step*5, center_y + step*5, center_y + step*5, center_y + step*5, center_y + step*5, center_y + step*5,
            center_y + step*4, center_y + step*4, center_y + step*4, center_y + step*4, center_y + step*4, center_y + step*4, center_y + step*4,
            center_y + step*3, center_y + step*3, center_y + step*3, center_y + step*3, center_y + step*3, center_y + step*3, center_y + step*3, center_y + step*3,
            center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2, center_y + step*2,
            center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step, center_y + step,
            center_y, center_y, center_y, center_y, center_y, center_y, center_y, center_y, center_y, center_y, center_y,
            center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step, center_y - step,
            center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2, center_y - step*2,
            center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3, center_y - step*3,
            center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4, center_y - step*4,
            center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5, center_y - step*5]

        else:
            #POINTS DATASET
            x=[10]
            y=[arenaY[1]-10]
            h=270

        #CONSTRUCT GRID
        grid_size=1
        x_grid=np.arange(arenaX[0],arenaX[1],grid_size)
        y_grid=np.arange(arenaY[0],arenaY[1],grid_size)
        self.x_mesh_security,self.y_mesh_security=np.meshgrid(x_grid,y_grid)
        #GRID CENTER POINT
        xc=self.x_mesh_security+(grid_size/2)
        yc=self.y_mesh_security+(grid_size/2)
        #PROCESSING
        for j in range(len(xc)):
            intensity_row=[]
            for k in range(len(xc[0])):
                kde_value_list=[]
                for i in range(len(x)):
                    #CALCULATE DISTANCE
                    d=math.sqrt((xc[j][k]-x[i])**2+(yc[j][k]-y[i])**2) 
                    if d<=h:
                        p=self.kde_quartic(d,h)
                    else:
                        p=0
                    kde_value_list.append(p)
                #SUM ALL INTENSITY VALUE
                p_total=sum(kde_value_list)
                intensity_row.append(p_total)
            security_intensity_list.append(intensity_row)

    def build_gradients(self):
        arousal_minimum = 100
        arousal_maximum = 0
        security_minimum = 100
        security_maximum = 0
        v_cnt = 0
        h_cnt = 0

        #look for min and max values
        for i in range(len(security_intensity_list)):
            for j in range(len(security_intensity_list[i])):
                if arousal_intensity_list[i][j] < arousal_minimum:
                    arousal_minimum = arousal_intensity_list[i][j]
                if arousal_intensity_list[i][j] > arousal_maximum:
                    arousal_maximum = arousal_intensity_list[i][j]
                if security_intensity_list[i][j] < security_minimum:
                    security_minimum = security_intensity_list[i][j]
                if security_intensity_list[i][j] > security_maximum:
                    security_maximum = security_intensity_list[i][j]

        if complex_gradient == True:
            mask = security_intensity_list[0][75]
            for i in range(len(security_intensity_list)):
                for j in range(len(security_intensity_list[i])):
                    if i < 75 or j > 125:
                        if security_intensity_list[i][j]<=mask:
                            security_intensity_list[i][j]=mask


        #Normalize gradient
        security_intensity=np.array(security_intensity_list)
        security_intensity=security_intensity/security_maximum
        if complex_gradient == True:
            self.security_intensity=abs(security_intensity-1)
        else:
            self.security_intensity=security_intensity

        arousal_intensity=np.array(arousal_intensity_list)
        arousal_intensity=arousal_intensity/arousal_maximum
        self.arousal_intensity=arousal_intensity

    def plot_gradients(self):
        global secIntensity_list, aroIntensity_list, TFsecurity_list, TFarousal_list
        #GRADIENTS
        ax1[0].cla()
        ax1[0].grid(False)
        ax1[0].plot(self.robot_x,self.robot_y,'ro', markersize=3)
        ax1[0].set_title("Arousal")
        ax1[0].pcolormesh(self.x_mesh_arousal,self.y_mesh_arousal,self.arousal_intensity, cmap = plt.get_cmap('viridis'))

        ax1[1].cla()
        ax1[1].grid(False)
        ax1[1].set_title("Security")
        ax1[1].plot(self.robot_x[-1],self.robot_y[-1],'ro')
        ax1[1].pcolormesh(self.x_mesh_security,self.y_mesh_security,self.security_intensity, cmap = plt.get_cmap('viridis'))

        fig1.canvas.flush_events()

        #DRIVE INTENSITY + FIRING RATE
        ax2[0].cla()
        ax2[0].grid(False)
        ax2[0].set_title("Mean Firing Rate")
        ax2[0].set_ylim(-0.1, 2)
        ax2[0].plot(TFsecurity_list, color='green', label='Security')
        ax2[0].plot(TFarousal_list, color='red', label='Arousal')
        ax2[0].legend(loc="upper left")

        ax2[1].cla()
        ax2[1].grid(False)
        ax2[1].set_ylim(-0.1, 1.1)
        ax2[1].set_title("Drive Intensity (Attractor Inputs)")
        ax2[1].plot(secIntensity_list, color='green', label='Security')
        ax2[1].plot(aroIntensity_list, color='red', label='Arousal')

        fig2.canvas.flush_events()

    def arousal_Lview(self):
        global dV_arousal, dVarousal_list
        self.q0_arousal, self.q1_arousal, self.q2_arousal, self.q3_arousal = 0,0,0,0

        for i in range(4):
            for j in range(3):
                self.q0_arousal += self.arousal_intensity[int(self.robot_y[-1]) + (j + 1), int(self.robot_x[-1]) - (i + 1)]
                self.q1_arousal += self.arousal_intensity[int(self.robot_y[-1]) + (j + 1), int(self.robot_x[-1]) + (i + 1)]
                self.q2_arousal += self.arousal_intensity[int(self.robot_y[-1]) - (j + 1), int(self.robot_x[-1]) - (i + 1)]
                self.q3_arousal += self.arousal_intensity[int(self.robot_y[-1]) - (j + 1), int(self.robot_x[-1]) + (i + 1)]

        self.q0_arousal /= 12
        self.q1_arousal /= 12
        self.q2_arousal /= 12
        self.q3_arousal /= 12
        
        
        self.LV_aro = (self.q0_arousal + self.q1_arousal + self.q2_arousal + self.q3_arousal) / 4
        self.distTo_aro = abs(dV_arousal - self.LV_aro)
        dVarousal_list.append(dV_arousal)

    def security_Lview(self):
        global dV_security, dVsecurity_list
        self.q0_security, self.q1_security, self.q2_security, self.q3_security = 0,0,0,0
        for i in range(4):
            for j in range(3):
                self.q0_security += self.security_intensity[int(self.robot_y[-1]) + (j + 1), int(self.robot_x[-1]) - (i + 1)]
                self.q1_security += self.security_intensity[int(self.robot_y[-1]) + (j + 1), int(self.robot_x[-1]) + (i + 1)]
                self.q2_security += self.security_intensity[int(self.robot_y[-1]) - (j + 1), int(self.robot_x[-1]) - (i + 1)]
                self.q3_security += self.security_intensity[int(self.robot_y[-1]) - (j + 1), int(self.robot_x[-1]) + (i + 1)]

        self.q0_security /= 12
        self.q1_security /= 12
        self.q2_security /= 12
        self.q3_security /= 12

        
        self.LV_secu = (self.q0_security + self.q1_security + self.q2_security + self.q3_security) / 4
        self.distTo_sec = abs(dV_security - self.LV_secu)
        dVsecurity_list.append(dV_security)

    def adsign(self):
        global dV_arousal, dV_security
        self.adsign_arousal = np.sign(dV_arousal - self.LV_aro)
        self.adsign_security = np.sign(dV_security - self.LV_secu)

    def hsign(self):
        if theta <= 112 and theta > 77: #UP
            self.hsign_arousal = np.sign(self.q1_arousal - self.q0_arousal)
            self.hsign_security = np.sign(self.q1_security - self.q0_security)
        elif theta <= 157 and theta > 112: #UP-L
            self.hsign_arousal = np.sign(((self.q0_arousal + self.q1_arousal)/2) - ((self.q0_arousal + self.q2_arousal)/2))
            self.hsign_security = np.sign(((self.q0_security + self.q1_security)/2) - ((self.q0_security + self.q2_security)/2))
        elif theta <= 202 and theta > 157: #L
            self.hsign_arousal = np.sign(self.q0_arousal - self.q2_arousal)
            self.hsign_security = np.sign(self.q0_security - self.q2_security)
        elif theta <= 247 and theta > 202: #DOWN-L
            self.hsign_arousal = np.sign(((self.q2_arousal + self.q0_arousal)/2) - ((self.q2_arousal + self.q3_arousal)/2))
            self.hsign_security = np.sign(((self.q2_security + self.q0_security)/2) - ((self.q2_security + self.q3_security)/2))
        elif theta <= 292 and theta > 247: #DOWN
            self.hsign_arousal = np.sign(self.q2_arousal - self.q3_arousal)
            self.hsign_security = np.sign(self.q2_security - self.q3_security)
        elif theta <= 337 and theta > 292: #DOWN-R
            self.hsign_arousal = np.sign(((self.q3_arousal + self.q2_arousal)/2) - ((self.q3_arousal + self.q1_arousal)/2))
            self.hsign_security = np.sign(((self.q3_security + self.q2_security)/2) - ((self.q3_security + self.q1_security)/2))
        elif theta <= 22 and theta > 337: #R
            self.hsign_arousal = np.sign(self.q3_arousal - self.q1_arousal)
            self.hsign_security = np.sign(self.q3_security - self.q1_security)
        elif theta <= 77 and theta > 22: #UP-R
            self.hsign_arousal = np.sign(((self.q1_arousal + self.q3_arousal)/2) - ((self.q1_arousal + self.q0_arousal)/2))
            self.hsign_security = np.sign(((self.q1_security + self.q3_security)/2) - ((self.q1_security + self.q0_security)/2))

    def homeostasis(self):
        global aVsecurity_list, aVarousal_list, aroIntensity_list, secIntensity_list, aroIntensity_list, secIntensity_list

        discount = 0.00001
        bonus = 0.001

        if complex_gradient == True:
            self.aVhomeo_arousal -= discount*5
        else:
            self.aVhomeo_arousal += discount*200
        self.aVhomeo_security -= discount*40

        if complex_gradient == True:
            if self.distTo_aro<0.1:
                self.aVhomeo_arousal += bonus*20
        else:
            if self.distTo_aro<0.1:
                self.aVhomeo_arousal -= bonus*5
        
        if self.distTo_sec<0.1:
            self.aVhomeo_security += bonus*10

        if self.aVhomeo_arousal < 0: self.aVhomeo_arousal = 0
        if self.aVhomeo_security < 0: self.aVhomeo_security = 0
        if self.aVhomeo_arousal > 1: self.aVhomeo_arousal = 1
        if self.aVhomeo_security > 1: self.aVhomeo_security = 1

        #Attractor input
        if complex_gradient == True:
            self.aroIntensity = 1 - self.aVhomeo_arousal
        else:
            self.aroIntensity = 0 + self.aVhomeo_arousal
        self.secIntensity = 1 - self.aVhomeo_security

        aVsecurity_list.append(self.aVhomeo_security)
        aVarousal_list.append(self.aVhomeo_arousal)
        aroIntensity_list.append(self.aroIntensity)
        secIntensity_list.append(self.secIntensity)


    def total_force(self):
        global TFarousal_list, TFsecurity_list
        #Attractor input amplification
        self.aroIntensity *= 200
        self.secIntensity *= 200
        self.arousalTF, self.securityTF = self.attractor.advance(self.aroIntensity, self.secIntensity)

        self.arousalTF /= 200 #40 - 400
        self.securityTF /= 200 #40 - 400

        TFarousal_list.append(self.arousalTF)
        TFsecurity_list.append(self.securityTF)

    def wheel_turning(self):
        self.wheel = -1 * ((self.hsign_arousal * self.adsign_arousal * self.arousalTF) + (self.hsign_security * self.adsign_security * self.securityTF)) * (1/2)

    def random_navigation(self):
        global theta
        theta_extra = 5

        if theta > 360:
            div = math.trunc(theta/360) #num of rounds
            div *= 360                  #round in degrees
            theta = theta%div            #new theta
        if theta < 0 and theta >= -360:
            theta +=360

        if(self.robot_x[-1]<arena_limit and self.robot_y[-1]<arena_limit): #Left-bottom
            theta = np.random.randint(20,70)
        elif(self.robot_x[-1]<arena_limit and self.robot_y[-1]>arenaY[1]-arena_limit): #Left-top
            theta = np.random.randint(290,340)
        elif(self.robot_x[-1]>arenaY[1]-arena_limit and self.robot_y[-1]<arena_limit): #Right-bottom
            theta = np.random.randint(110, 160)
        elif(self.robot_x[-1]>arenaY[1]-arena_limit and self.robot_y[-1]>arenaY[1]-arena_limit): #Right-top
            theta = np.random.randint(200,250)
        elif( self.robot_x[-1]<arena_limit ): #Left
            if theta <=180:
                theta -= theta_extra
            else:
                theta += theta_extra
        elif(self.robot_x[-1]>arenaY[1]-arena_limit ): #Right
            if theta <=180 and theta >= 0:
                theta += theta_extra
            elif theta <= 0:
                theta = 0
            else:
                theta -= theta_extra
        elif(self.robot_y[-1]<arena_limit): #Bottom
            if theta >= 90 and theta <=270:
                theta -= theta_extra
            else:
                theta += theta_extra
        elif(self.robot_y[-1]>arenaY[1]-arena_limit): #Top
            if theta >= 90 and theta <=270:
                theta += theta_extra
            else:
                theta -=theta_extra
        else:
            theta = theta + random.gauss(0, nav_noise) + self.wheel*wheel_w


        #test
        check_x = self.robot_x[-1]+self.conv(theta)[0] + np.random.uniform(-0.5,0.5)
        check_y = self.robot_y[-1]+self.conv(theta)[1] + np.random.uniform(-0.5,0.5)
        if check_x >= 4 and check_x <= arenaY[1] - 4 and check_y >= 4 and check_y <= arenaY[1] - 4:
            self.robot_x.append(check_x)
            self.robot_y.append(check_y)
        else:
            self.robot_x.append(self.robot_x[-1])
            self.robot_y.append(self.robot_y[-1])


    def save_data(self):
        global aVarousal_list, dVarousal_list, aVsecurity_list, dVsecurity_list, aroIntensity_list, secIntensity_list, TFarousal_list, TFsecurity_list

        if complex_gradient == True:
            csv_namefile = '/home/roboticslab/Robotology/Repos/allostractor/data/cross_conditions/Q-Var_complex/' + foldername + str(simulation+1) + '.csv'
        else:
            csv_namefile = '/home/roboticslab/Robotology/Repos/allostractor/data/cross_conditions/Q-Var/' + foldername + str(simulation+1) + '.csv'
        
        print(csv_namefile)
        with open(csv_namefile, mode='w') as csv_file:
            csv_writer = csv.DictWriter(csv_file, fieldnames=['q', 'var', 'Xposition', 'Yposition', 'aVarousal', 'dVarousal', 'aVsecurity', 'dVsecurity', 'aroIntensity', 'secIntensity', 'TFarousal', 'TFsecurity'])
            csv_writer.writeheader()
            for i in range(episodes):
                csv_writer.writerow({'q': allo.attractor.q, 'var': allo.attractor.var, 'Xposition': self.robot_x[i], 'Yposition': self.robot_y[i], 'aVarousal': aVarousal_list[i], 'dVarousal': dVarousal_list[i],
                    'aVsecurity': aVsecurity_list[i], 'dVsecurity': dVsecurity_list[i], 'aroIntensity': aroIntensity_list[i], 'secIntensity': secIntensity_list[i],
                    'TFarousal': TFarousal_list[i], 'TFsecurity': TFsecurity_list[i]})

    def clean(self):
        global aVarousal_list, dVarousal_list, aVsecurity_list, dVsecurity_list, security_intensity_list, arousal_intensity_list, aroIntensity_list, secIntensity_list, TFarousal_list, TFsecurity_list
        self.robot_x = [random.randint(10,190)]
        self.robot_y = [random.randint(10,190)]
        security_intensity_list=[]
        arousal_intensity_list=[]
        aVarousal_list = []
        dVarousal_list = []
        aVsecurity_list = []
        dVsecurity_list = []
        TFarousal_list = []
        TFsecurity_list = []
        aroIntensity_list = []
        secIntensity_list = []
        self.aVhomeo_security = 1
        if complex_gradient == True:
            self.aVhomeo_arousal = 1
        else:
            self.aVhomeo_arousal = 0
        

    def run(self, episodes, i):
        global simulation, foldername
        simulation = i

        for i in range(episodes):
            self.arousal_Lview()
            self.security_Lview()
            self.adsign()
            self.hsign()
            self.homeostasis()
            self.total_force()
            self.wheel_turning()
            self.random_navigation()
            if plots == True:
                self.plot_gradients()
        self.save_data()
        self.clean()


############################################

allo = Allostasis_2010()

if __name__ == '__main__':
    try:
        if Group_simulations == True:
            nq= 11
            nvar= 11

            for a in range(nq):
                if a == 0:
                    folderq = 'q00'
                    allo.attractor.q = 0
                if a == 1:
                    folderq = 'q01'
                    allo.attractor.q = .1
                if a == 2:
                    folderq = 'q02'
                    allo.attractor.q = .2
                if a == 3:
                    folderq = 'q03'
                    allo.attractor.q = .3
                if a == 4:
                    folderq = 'q04'
                    allo.attractor.q = .4
                if a == 5:
                    folderq = 'q05'
                    allo.attractor.q = .5
                if a == 6:
                    folderq = 'q06'
                    allo.attractor.q = .6
                if a == 7:
                    folderq = 'q07'
                    allo.attractor.q = .7
                if a == 8:
                    folderq = 'q08'
                    allo.attractor.q = .8
                if a == 9:
                    folderq = 'q09'
                    allo.attractor.q = .9
                if a == 10:
                    folderq = 'q10'
                    allo.attractor.q = 1
                

                for b in range(nvar):
                    if b == 0:
                        foldervar = 'var0/'
                        allo.attractor.var = 0
                        foldername = folderq+foldervar
                    if b == 1:
                        foldervar = 'var10/'
                        allo.attractor.var = 10
                        foldername = folderq+foldervar
                    if b == 2:
                        foldervar = 'var20/'
                        allo.attractor.var = 20
                        foldername = folderq+foldervar
                    if b == 3:
                        foldervar = 'var30/'
                        allo.attractor.var = 30
                        foldername = folderq+foldervar
                    if b == 4:
                        foldervar = 'var40/'
                        allo.attractor.var = 40
                        foldername = folderq+foldervar
                    if b == 5:
                        foldervar = 'var50/'
                        allo.attractor.var = 50
                        foldername = folderq+foldervar
                    if b == 6:
                        foldervar = 'var60/'
                        allo.attractor.var = 60
                        foldername = folderq+foldervar
                    if b == 7:
                        foldervar = 'var70/'
                        allo.attractor.var = 70
                        foldername = folderq+foldervar
                    if b == 8:
                        foldervar = 'var80/'
                        allo.attractor.var = 80
                        foldername = folderq+foldervar
                    if b == 9:
                        foldervar = 'var90/'
                        allo.attractor.var = 90
                        foldername = folderq+foldervar
                    if b == 10:
                        foldervar = 'var100/'
                        allo.attractor.var = 100
                        foldername = folderq+foldervar


                    for c in range(num_simulations):
                        allo.run(episodes, c)

        else:
            allo.run(episodes, 0)

    except KeyboardInterrupt:
        print('Simulation interrupted')