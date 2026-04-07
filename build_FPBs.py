#-*-coding: UTF-8-*-
#####Units: Length-m, Force-kN, mass-ton, Stress-kpa(10e-3MPa), g=9.81m/s2
#####Units: Length-mm, Force-N, mass-ton, Stress-Mpa, g=9810mm/s2 pho=ton/mm3
#########################################################################
#  Author: Mingke Li
#  Environemet: Successfully executed in python 3.8
#  Date: 2023-02-27
#########################################################################
########################---导入必要模块---#################################
import os
import shutil
import numpy as np
from abaqus import *
from abaqusConstants import *
from symbolicConstants import *
from caeModules import *
from odbAccess import *
import regionToolset
import os

#
# # ##############################支座#################################
# h_bear = 240
# x_top = 550
# x_bot = 700
# x_plate = 508
# h_bot_side = 100
# R = 780
# x_slide = 310
# x_core = 374
# H_add_bear = 20
# [gm_name, file_dic] = ['Extracted_vel_RSN1505','half_model_101']
# os.chdir("D:\\18-paper\\half_model\\"+file_dic+"\\01_abaqus")


class Build_FPBs():

    def __init__(self, R, x_slide, x_core, x_plate, x_top, x_bot, h_bear, h_top_side, h_bot_side, H_add_bear):
        """
        Initialize the class
        ------------------------------------------
        Inputs:
            caseNumber(int)-the case number
            waveNumber(int)-the ground motion number
        """
        self.h_bear = h_bear
        self.h_top_side = h_top_side
        self.x_top = x_top
        self.x_bot = x_bot
        self.x_plate = x_plate
        self.h_bot_side = h_bot_side
        self.R = R
        self.x_slide = x_slide
        self.x_core = x_core
        self.H_add_bear = H_add_bear

    def FPB_Bottom(self):
        s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
                                                    sheetSize=1200.0)
        g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
        s.setPrimaryObject(option=STANDALONE)
        s.ConstructionLine(point1=(0.0, -100.0), point2=(0.0, 100.0))
        s.FixedConstraint(entity=g[2])
        s.Arc3Points(point1=(self.x_plate / 2, self.h_bot_side + self.H_add_bear),
                     point2=(-self.x_plate / 2, self.h_bot_side + self.H_add_bear),
                     point3=(0.0, -self.R + self.h_bot_side + self.H_add_bear + np.sqrt(self.R * self.R - (self.x_plate / 2) * (self.x_plate / 2))))

        s.Line(point1=(self.x_plate / 2, self.h_bot_side + self.H_add_bear),
               point2=(self.x_bot / 2, self.h_bot_side + self.H_add_bear))
        s.HorizontalConstraint(entity=g[4], addUndoState=False)
        s.Line(point1=(self.x_bot / 2, self.h_bot_side + self.H_add_bear),
               point2=(self.x_bot / 2, 0.0))
        s.VerticalConstraint(entity=g[5], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[4], entity2=g[5], addUndoState=False)
        s.Line(point1=(self.x_bot / 2, 0.0), point2=(0.0, 0.0))
        s.HorizontalConstraint(entity=g[6], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[5], entity2=g[6], addUndoState=False)
        s.Line(point1=(0.0, 0.0),
               point2=(0.0, -self.R + self.h_bot_side + self.H_add_bear + np.sqrt(self.R * self.R - (self.x_plate / 2) * (self.x_plate / 2))))
        s.VerticalConstraint(entity=g[7], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[6], entity2=g[7], addUndoState=False)
        s.autoTrimCurve(curve1=g[3], point1=(-self.x_plate / 2+0.001, self.h_bot_side + self.H_add_bear))
        p = mdb.models['Model-1'].Part(name='bottom', dimensionality=THREE_D,
                                       type=DEFORMABLE_BODY)
        p = mdb.models['Model-1'].parts['bottom']
        p.BaseSolidRevolve(sketch=s, angle=360.0, flipRevolveDirection=OFF)
        s.unsetPrimaryObject()
        p = mdb.models['Model-1'].parts['bottom']
        session.viewports['Viewport: 1'].setValues(displayedObject=p)
        del mdb.models['Model-1'].sketches['__profile__']

# # ------------------------------------top_para-----------------------------------
    def FPB_Top(self):


        s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
            sheetSize=1200.0)
        g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
        s.setPrimaryObject(option=STANDALONE)
        s.ConstructionLine(point1=(0.0, -600.0), point2=(0.0, 600.0))
        s.FixedConstraint(entity=g[2])
        s.Arc3Points(point1=(self.x_plate/2, self.h_bear-self.h_top_side+self.H_add_bear),
                     point2=(-self.x_plate/2, self.h_bear-self.h_top_side+self.H_add_bear),
                     point3=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))))
        s.Line(point1=(self.x_plate/2, self.h_bear-self.h_top_side+self.H_add_bear), point2=(self.x_top/2, self.h_bear-self.h_top_side+self.H_add_bear))
        s.HorizontalConstraint(entity=g[4], addUndoState=False)
        s.Line(point1=(self.x_top/2, self.h_bear-self.h_top_side+self.H_add_bear),
               point2=(self.x_top/2, self.h_bear+self.H_add_bear))
        s.VerticalConstraint(entity=g[5], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[4], entity2=g[5], addUndoState=False)
        s.Line(point1=(self.x_top/2, self.h_bear+self.H_add_bear),
               point2=(0.0, self.h_bear+self.H_add_bear))
        s.HorizontalConstraint(entity=g[6], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[5], entity2=g[6], addUndoState=False)
        s.Line(point1=(0.0, self.h_bear+self.H_add_bear),
               point2=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))))
        s.VerticalConstraint(entity=g[7], addUndoState=False)
        s.PerpendicularConstraint(entity1=g[6], entity2=g[7], addUndoState=False)
        s.autoTrimCurve(curve1=g[3], point1=(-self.x_plate/2+0.001, self.h_bear-self.h_top_side+self.H_add_bear))
        p = mdb.models['Model-1'].Part(name='top', dimensionality=THREE_D,
            type=DEFORMABLE_BODY)
        p = mdb.models['Model-1'].parts['top']
        p.BaseSolidRevolve(sketch=s, angle=360.0, flipRevolveDirection=OFF)
        s.unsetPrimaryObject()
        p = mdb.models['Model-1'].parts['top']
        session.viewports['Viewport: 1'].setValues(displayedObject=p)
        del mdb.models['Model-1'].sketches['__profile__']

# # ----------------------------------CORE_para-----------------------------------

    def FPB_Core(self):

        print(-self.x_core/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))-self.R-4)
        print((-self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7))
        print((-self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7))
        print((-self.x_core/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))+4))
        print(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7)
        print(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7)


        s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
            sheetSize=1000.0)
        g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
        s.setPrimaryObject(option=STANDALONE)
        s.ConstructionLine(point1=(0.0, -500.0), point2=(0.0, 500.0))
        s.FixedConstraint(entity=g[2])
        s.Arc3Points(point1=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
                     point2=(-self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
                     point3=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7))

        s.Arc3Points(point1=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7),
                     point2=(-self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7),
                     point3=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7))

        s.Arc3Points(point1=(self.x_core/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))-self.R-4),
                     point2=(-self.x_core/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))-self.R-4),
                     point3=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-4),)

        s.Arc3Points(point1=(self.x_core/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))+4),
                     point2=(-self.x_core/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))+4),
                     point3=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+4),)

        s.Line(point1=(self.x_core/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))+4),
               point2=(self.x_core/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))-self.R-4))
        s.VerticalConstraint(entity=g[7], addUndoState=False)
        s.Line(point1=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-4),
               point2=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7))
        s.VerticalConstraint(entity=g[8], addUndoState=False)
        s.Line(point1=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
               point2=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+4))
        s.VerticalConstraint(entity=g[9], addUndoState=False)
        s.Line(point1=(0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7),
               point2=(0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7))
        s.VerticalConstraint(entity=g[10], addUndoState=False)

        s.autoTrimCurve(curve1=g[5], point1=(-self.x_core/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))-self.R-4))
        s.autoTrimCurve(curve1=g[4], point1=(-self.x_slide/2+0.01, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7))
        s.autoTrimCurve(curve1=g[3], point1=(-self.x_slide/2+0.01, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7))
        s.autoTrimCurve(curve1=g[6], point1=(-self.x_core/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_core/2)*(self.x_core/2))+4))
        s.autoTrimCurve(curve1=g[14], point1=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7))
        s.autoTrimCurve(curve1=g[11], point1=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7))
        p = mdb.models['Model-1'].Part(name='core', dimensionality=THREE_D,
            type=DEFORMABLE_BODY)
        p = mdb.models['Model-1'].parts['core']
        p.BaseSolidRevolve(sketch=s, angle=360.0, flipRevolveDirection=OFF)
        s.unsetPrimaryObject()
        p = mdb.models['Model-1'].parts['core']
        session.viewports['Viewport: 1'].setValues(displayedObject=p)
        del mdb.models['Model-1'].sketches['__profile__']






# ----------------------------------slider—bot_para-----------------------------------

    def FPB_Sliderbot(self):
        s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
            sheetSize=1000.0)
        g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
        s.setPrimaryObject(option=STANDALONE)
        s.ConstructionLine(point1=(0.0, -500.0), point2=(0.0, 500.0))

        s.Arc3Points(point1=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
                     point2=(-self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
                     point3=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7))
        s.Arc3Points(point1=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))),
                     point2=(-self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))),
                     point3=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))))
        s.Line(point1=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+7),
               point2=(0.0, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))))
        s.VerticalConstraint(entity=g[5], addUndoState=False)
        s.Line(point1=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7),
               point2=(self.x_slide/2, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))))
        s.VerticalConstraint(entity=g[6], addUndoState=False)
        s.autoTrimCurve(curve1=g[3], point1=(-self.x_slide/2+0.01, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))+7))
        s.autoTrimCurve(curve1=g[4], point1=(-self.x_slide/2+0.01, -self.R+self.h_bot_side+self.H_add_bear+np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+self.R-np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))))
        p = mdb.models['Model-1'].Part(name='slider_bottom', dimensionality=THREE_D,
            type=DEFORMABLE_BODY)
        p = mdb.models['Model-1'].parts['slider_bottom']
        p.BaseSolidRevolve(sketch=s, angle=360.0, flipRevolveDirection=OFF)
        s.unsetPrimaryObject()
        p = mdb.models['Model-1'].parts['slider_bottom']
        session.viewports['Viewport: 1'].setValues(displayedObject=p)
        del mdb.models['Model-1'].sketches['__profile__']

# ----------------------------------slider—top_para-----------------------------------
    def FPB_Slidertop(self):
        s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
            sheetSize=1000.0)
        g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
        s.setPrimaryObject(option=STANDALONE)
        s.ConstructionLine(point1=(0.0, -500.0), point2=(0.0, 500.0))

        s.Arc3Points(point1=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R),
                     point2=(-self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R),
                     point3=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))))
        s.Arc3Points(point1=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7),
                     point2=(-self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7),
                     point3=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7))
        s.Line(point1=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))),
               point2=(0.0, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))-7))
        s.VerticalConstraint(entity=g[5], addUndoState=False)
        s.Line(point1=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R),
               point2=(self.x_slide/2, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7))
        s.VerticalConstraint(entity=g[6], addUndoState=False)
        s.autoTrimCurve(curve1=g[3], point1=(-self.x_slide/2+0.01, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R))
        s.autoTrimCurve(curve1=g[4], point1=(-self.x_slide/2+0.01, self.R-self.h_top_side+self.h_bear+self.H_add_bear-np.sqrt(self.R*self.R-(self.x_plate/2)*(self.x_plate/2))+np.sqrt(self.R*self.R-(self.x_slide/2)*(self.x_slide/2))-self.R-7))
        p = mdb.models['Model-1'].Part(name='slider_top', dimensionality=THREE_D,
            type=DEFORMABLE_BODY)
        p = mdb.models['Model-1'].parts['slider_top']
        p.BaseSolidRevolve(sketch=s, angle=360.0, flipRevolveDirection=OFF)
        s.unsetPrimaryObject()
        p = mdb.models['Model-1'].parts['slider_top']
        session.viewports['Viewport: 1'].setValues(displayedObject=p)
        del mdb.models['Model-1'].sketches['__profile__']

# #######################mesh_支座#########################
    def Mesh_FPB_Bottom(self):
        # ----------------------------------bottom-----------------------------------

        p = mdb.models['Model-1'].parts['bottom']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#1 ]',), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point1=v[2], point2=v[1], point3=v[3],
                                          cells=pickedCells)

        p = mdb.models['Model-1'].parts['bottom']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#3 ]',), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point3=v[0], cells=pickedCells,
                                          point1=p.InterestingPoint(edge=e[12], rule=MIDDLE),
                                          point2=p.InterestingPoint(edge=e[11], rule=MIDDLE))
        p = mdb.models['Model-1'].parts['bottom']
        p.seedPart(size=45.0, deviationFactor=0.1, minSizeFactor=0.1)
        p = mdb.models['Model-1'].parts['bottom']
        p.generateMesh()


        # p = mdb.models['Model-1'].parts['bottom']
        # p.seedPart(size=45.0, deviationFactor=0.1, minSizeFactor=0.1)
        # p = mdb.models['Model-1'].parts['bottom']
        # c = p.cells
        # pickedRegions = c.getSequenceFromMask(mask=('[#f ]', ), )
        # p.deleteMesh(regions=pickedRegions)
        # p = mdb.models['Model-1'].parts['bottom']
        # e = p.edges
        # pickedEdges = e.getSequenceFromMask(mask=('[#1 ]', ), )
        # p.seedEdgeByNumber(edges=pickedEdges, number=4, constraint=FINER)
        # p = mdb.models['Model-1'].parts['bottom']
        # p.generateMesh()
        elemType1 = mesh.ElemType(elemCode=C3D8R, elemLibrary=EXPLICIT,
            kinematicSplit=AVERAGE_STRAIN, secondOrderAccuracy=OFF,
            hourglassControl=STIFFNESS, distortionControl=DEFAULT)
        elemType2 = mesh.ElemType(elemCode=C3D6, elemLibrary=EXPLICIT)
        elemType3 = mesh.ElemType(elemCode=C3D4, elemLibrary=EXPLICIT)
        p = mdb.models['Model-1'].parts['bottom']
        c = p.cells
        cells = c.getSequenceFromMask(mask=('[#f ]', ), )
        pickedRegions =(cells, )
        p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2,
            elemType3))
# -----------------------------------top-----------------------------------

    def Mesh_FPB_Top(self):
        p = mdb.models['Model-1'].parts['top']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#1 ]', ), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point2=v[0], cells=pickedCells,
            point1=p.InterestingPoint(edge=e[0], rule=MIDDLE),
            point3=p.InterestingPoint(edge=e[1], rule=MIDDLE))
        p = mdb.models['Model-1'].parts['top']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#3 ]', ), )
        v1, e1, d1 = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(cells=pickedCells, point1=p.InterestingPoint(
            edge=e1[11], rule=MIDDLE), point2=p.InterestingPoint(edge=e1[10],
            rule=MIDDLE), point3=p.InterestingPoint(edge=e1[9], rule=CENTER))
        p = mdb.models['Model-1'].parts['top']
        p.seedPart(size=45.0, deviationFactor=0.1, minSizeFactor=0.1)
        p = mdb.models['Model-1'].parts['top']
        c = p.cells
        pickedRegions = c.getSequenceFromMask(mask=('[#f ]', ), )
        p.deleteMesh(regions=pickedRegions)
        p = mdb.models['Model-1'].parts['top']
        e = p.edges
        pickedEdges = e.getSequenceFromMask(mask=('[#1 ]', ), )
        p.seedEdgeByNumber(edges=pickedEdges, number=4, constraint=FINER)
        p = mdb.models['Model-1'].parts['top']
        p.generateMesh()
        elemType1 = mesh.ElemType(elemCode=C3D8R, elemLibrary=EXPLICIT,
            kinematicSplit=AVERAGE_STRAIN, secondOrderAccuracy=OFF,
            hourglassControl=STIFFNESS, distortionControl=DEFAULT)
        elemType2 = mesh.ElemType(elemCode=C3D6, elemLibrary=EXPLICIT)
        elemType3 = mesh.ElemType(elemCode=C3D4, elemLibrary=EXPLICIT)
        p = mdb.models['Model-1'].parts['top']
        c = p.cells
        cells = c.getSequenceFromMask(mask=('[#f ]', ), )
        pickedRegions =(cells, )
        p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2,
            elemType3))

# -------------------------------slider--------------------------------
    def Mesh_FPB_Sliderbot(self):
        # p = mdb.models['Model-1'].parts['slider_bottom']
        # session.viewports['Viewport: 1'].setValues(displayedObject=p)
        p = mdb.models['Model-1'].parts['slider_bottom']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#1 ]',), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point1=v[0], point3=v[1], cells=pickedCells,
                                          point2=p.InterestingPoint(edge=e[2], rule=CENTER))
        p = mdb.models['Model-1'].parts['slider_bottom']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#3 ]',), )
        v1, e1, d1 = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(cells=pickedCells, point1=p.InterestingPoint(edge=e1[9], rule=MIDDLE), point2=p.InterestingPoint(edge=e1[7],
                                                                rule=MIDDLE), point3=p.InterestingPoint(edge=e1[7], rule=CENTER))
        p = mdb.models['Model-1'].parts['slider_bottom']
        p.seedPart(size=20.0, deviationFactor=0.1, minSizeFactor=0.1)
        p = mdb.models['Model-1'].parts['slider_bottom']
        p.generateMesh()
        elemType1 = mesh.ElemType(elemCode=C3D8R, elemLibrary=EXPLICIT,
            kinematicSplit=AVERAGE_STRAIN, secondOrderAccuracy=OFF,
            hourglassControl=STIFFNESS, distortionControl=DEFAULT)
        elemType2 = mesh.ElemType(elemCode=C3D6, elemLibrary=EXPLICIT)
        elemType3 = mesh.ElemType(elemCode=C3D4, elemLibrary=EXPLICIT)
        p = mdb.models['Model-1'].parts['slider_bottom']
        c = p.cells
        cells = c.getSequenceFromMask(mask=('[#f ]', ), )
        pickedRegions =(cells, )
        p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2,
            elemType3))

    def Mesh_FPB_Slidertop(self):
        # p = mdb.models['Model-1'].parts['slider_top']
        # session.viewports['Viewport: 1'].setValues(displayedObject=p)
        p = mdb.models['Model-1'].parts['slider_top']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#1 ]', ), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point1=v[0], point2=v[3], point3=v[2],
            cells=pickedCells)
        p = mdb.models['Model-1'].parts['slider_top']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#3 ]', ), )
        v1, e1, d1 = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point1=v1[3], cells=pickedCells,
            point2=p.InterestingPoint(edge=e1[9], rule=MIDDLE),
            point3=p.InterestingPoint(edge=e1[8], rule=MIDDLE))
        p = mdb.models['Model-1'].parts['slider_top']
        p.seedPart(size=20.0, deviationFactor=0.1, minSizeFactor=0.1)
        p = mdb.models['Model-1'].parts['slider_top']
        p.generateMesh()
        elemType1 = mesh.ElemType(elemCode=C3D8R, elemLibrary=EXPLICIT,
            kinematicSplit=AVERAGE_STRAIN, secondOrderAccuracy=OFF,
            hourglassControl=STIFFNESS, distortionControl=DEFAULT)
        elemType2 = mesh.ElemType(elemCode=C3D6, elemLibrary=EXPLICIT)
        elemType3 = mesh.ElemType(elemCode=C3D4, elemLibrary=EXPLICIT)
        p = mdb.models['Model-1'].parts['slider_top']
        c = p.cells
        cells = c.getSequenceFromMask(mask=('[#f ]', ), )
        pickedRegions =(cells, )
        p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2,
            elemType3))

# --------------------------------core----------------------------
    def Mesh_FPB_Core(self):
        # p = mdb.models['Model-1'].parts['core']
        # session.viewports['Viewport: 1'].setValues(displayedObject=p)
        p = mdb.models['Model-1'].parts['core']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#1 ]',), )
        v, e, d = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(point2=v[5], point3=v[6], cells=pickedCells,
                                          point1=p.InterestingPoint(edge=e[7], rule=CENTER))
        p = mdb.models['Model-1'].parts['core']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#3 ]',), )
        v1, e1, d1 = p.vertices, p.edges, p.datums
        p.PartitionCellByPlaneThreePoints(cells=pickedCells, point1=p.InterestingPoint(
            edge=e1[18], rule=CENTER), point2=p.InterestingPoint(edge=e1[23],
                                                                 rule=MIDDLE),
                                          point3=p.InterestingPoint(edge=e1[25], rule=MIDDLE))
        p = mdb.models['Model-1'].parts['core']
        c = p.cells
        pickedCells = c.getSequenceFromMask(mask=('[#f ]',), )
        f = p.faces
        p.PartitionCellByExtendFace(extendFace=f[23], cells=pickedCells)

        # p = mdb.models['Model-1'].parts['core']
        # c = p.cells
        # pickedCells = c.getSequenceFromMask(mask=('[#1 ]', ), )
        # v, e, d = p.vertices, p.edges, p.datums
        # p.PartitionCellByPlaneThreePoints(point1=v[2], point2=v[1], cells=pickedCells,
        #     point3=p.InterestingPoint(edge=e[2], rule=MIDDLE))
        # p = mdb.models['Model-1'].parts['core']
        # c = p.cells
        # pickedCells = c.getSequenceFromMask(mask=('[#3 ]', ), )
        # v, e, d = p.vertices, p.edges, p.datums
        # p.PartitionCellByPlaneThreePoints(point1=v[8], cells=pickedCells,
        #     point2=p.InterestingPoint(edge=e[23], rule=MIDDLE),
        #     point3=p.InterestingPoint(edge=e[25], rule=MIDDLE))
        # p = mdb.models['Model-1'].parts['core']
        # c = p.cells
        # pickedCells = c.getSequenceFromMask(mask=('[#f ]', ), )
        # f = p.faces
        # p.PartitionCellByExtendFace(extendFace=f[23], cells=pickedCells)

        p = mdb.models['Model-1'].parts['core']
        p.seedPart(size=25.0, deviationFactor=0.1, minSizeFactor=0.1)
        p = mdb.models['Model-1'].parts['core']
        e = p.edges
        pickedEdges = e.getSequenceFromMask(mask=('[#40000 ]', ), )
        p.seedEdgeByNumber(edges=pickedEdges, number=2, constraint=FINER)
        p = mdb.models['Model-1'].parts['core']
        e = p.edges
        pickedEdges = e.getSequenceFromMask(mask=('[#10000000 ]', ), )
        p.seedEdgeByNumber(edges=pickedEdges, number=2, constraint=FINER)
        p = mdb.models['Model-1'].parts['core']
        p.generateMesh()
        elemType1 = mesh.ElemType(elemCode=C3D8R, elemLibrary=EXPLICIT,
            kinematicSplit=AVERAGE_STRAIN, secondOrderAccuracy=OFF,
            hourglassControl=STIFFNESS, distortionControl=DEFAULT)
        elemType2 = mesh.ElemType(elemCode=C3D6, elemLibrary=EXPLICIT)
        elemType3 = mesh.ElemType(elemCode=C3D4, elemLibrary=EXPLICIT)
        p = mdb.models['Model-1'].parts['core']
        c = p.cells
        cells = c.getSequenceFromMask(mask=('[#ff ]', ), )
        pickedRegions =(cells, )
        p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2,
            elemType3))