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
from build_FPBs import Build_FPBs
from read_file import TxtTableReader


reader = TxtTableReader("parameters.txt")

file_name, W_capacity, X_design, R, mu, x_slide, x_core, x_plate, x_top, x_bot, H_core, h_bear, h_top_side, h_bot_side = second_row = reader.get_row(80)

print(W_capacity)
os.chdir("01_abaqus")

H_add_bear = 0
FPBs = Build_FPBs(R, x_slide, x_core, x_plate, x_top, x_bot, h_bear, h_top_side, h_bot_side, H_add_bear)

FPBs.FPB_Bottom()
FPBs.FPB_Top()
FPBs.FPB_Core()
FPBs.FPB_Sliderbot()
FPBs.FPB_Slidertop()

FPBs.Mesh_FPB_Bottom()
FPBs.Mesh_FPB_Top()
FPBs.Mesh_FPB_Sliderbot()
FPBs.Mesh_FPB_Slidertop()
FPBs.Mesh_FPB_Core()

a = mdb.models['Model-1'].rootAssembly
a.DatumCsysByDefault(CARTESIAN)
p = mdb.models['Model-1'].parts['bottom']
a.Instance(name='bottom-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['core']
a.Instance(name='core-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['slider_bottom']
a.Instance(name='slider_bottom-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['slider_top']
a.Instance(name='slider_top-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['top']
a.Instance(name='top-1', part=p, dependent=ON)

# ###########################step#######################################
mdb.models['Model-1'].ExplicitDynamicsStep(name='Step-1', previous='Initial',
    timePeriod=0.5, massScaling=((SEMI_AUTOMATIC, MODEL, AT_BEGINNING, 1.0,
    0.0, None, 0, 0, 0.0, 0.0, 0, None), ), improvedDtMethod=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Step-1')


mdb.models['Model-1'].ExplicitDynamicsStep(name='Step-2', previous='Step-1',
    timePeriod=5.0, massScaling=((SEMI_AUTOMATIC, MODEL, AT_BEGINNING, 1.0,
    0.0, None, 0, 0, 0.0, 0.0, 0, None), ), improvedDtMethod=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Step-2')


# ###############################材料#################################
mdb.models['Model-1'].Material(name='Steel')
mdb.models['Model-1'].materials['Steel'].Density(table=((7.8e-09, ), ))
mdb.models['Model-1'].materials['Steel'].Elastic(table=((210000.0, 0.3), ))

mdb.models['Model-1'].Material(name='PTEE')
mdb.models['Model-1'].materials['PTEE'].Density(table=((7.8e-09, ), ))
mdb.models['Model-1'].materials['PTEE'].Elastic(table=((360.0, 0.3), ))
mdb.models['Model-1'].materials['PTEE'].Plastic(scaleStress=None, table=(
    (30.6, 0.0), (30.85, 0.004305556), (31.095, 0.008625), (31.335,
    0.012958333), (31.57, 0.017305556), (31.8, 0.021666667), (32.025,
    0.026041667), (32.245, 0.030430556), (32.475, 0.034791667), (32.715,
    0.039125), (32.965, 0.043430556), (33.225, 0.047708333), (33.495,
    0.051958333), (33.785, 0.056152778), (34.095, 0.060291667), (34.425,
    0.064375), (34.775, 0.068402778), (35.138, 0.072394444), (35.514, 0.07635),
    (35.903, 0.080269444), (36.305, 0.084152778), (36.72, 0.088), (37.148,
    0.091811111), (37.586, 0.095594444), (38.034, 0.09935), (38.492,
    0.103077778), (38.96, 0.106777778), (39.435, 0.110458333), (39.917,
    0.114119444), (40.406, 0.117761111), (40.902, 0.121383333), (41.405,
    0.124986111), (41.915, 0.128569444), (42.432, 0.132133333), (42.956,
    0.135677778), (43.487, 0.139202778), (44.025, 0.142708333), (44.57,
    0.146194444), (45.122, 0.149661111), (45.681, 0.153108333), (46.247,
    0.156536111), (46.82, 0.159944444), (47.4, 0.163333333), (47.987,
    0.166702778), (48.581, 0.170052778), (49.182, 0.173383333), (49.79,
    0.176694444), (50.405, 0.179986111), (51.027, 0.183258333), (51.656,
    0.186511111), (52.292, 0.189744444), (52.935, 0.192958333), (53.585,
    0.196152778), (54.242, 0.199327778), (54.906, 0.202483333), (55.577,
    0.205619444), (56.255, 0.208736111), (56.94, 0.211833333), (57.632,
    0.214911111), (58.331, 0.217969444), (59.037, 0.221008333), (59.75,
    0.224027778), (60.47, 0.227027778), (61.197, 0.230008333), (61.931,
    0.232969444), (62.672, 0.235911111), (63.42, 0.238833333), (64.175,
    0.241736111), (64.937, 0.244619444), (65.706, 0.247483333), (66.482,
    0.250327778), (67.265, 0.253152778), (68.055, 0.255958333), (68.852,
    0.258744444), (69.656, 0.261511111), (70.467, 0.264258333), (71.285,
    0.266986111), (72.11, 0.269694444), (72.942, 0.272383333), (73.781,
    0.275052778), (74.627, 0.277702778), (75.48, 0.280333333), (76.34,
    0.282944444), (77.207, 0.285536111), (78.081, 0.288108333), (78.962,
    0.290661111), (79.85, 0.293194444), (80.745, 0.295708333), (81.647,
    0.298202778), (82.556, 0.300677778), (83.472, 0.303133333), (84.395,
    0.305569444), (85.325, 0.307986111), (86.262, 0.310383333), (87.206,
    0.312761111), (88.157, 0.315119444), (89.115, 0.317458333), (90.08,
    0.319777778), (91.052, 0.322077778), (92.031, 0.324358333), (93.017,
    0.326619444), (94.01, 0.328861111), (95.01, 0.331083333), (96.017,
    0.333286111), (97.031, 0.335469444), (98.052, 0.337633333), (99.08,
    0.339777778), (100.115, 0.341902778), (101.157, 0.344008333), (102.206,
    0.346094444), (103.262, 0.348161111), (104.325, 0.350208333), (105.395,
    0.352236111), (106.472, 0.354244444), (107.556, 0.356233333), (108.647,
    0.358202778), (109.745, 0.360152778), (110.85, 0.362083333), (111.962,
    0.363994444), (113.081, 0.365886111), (114.207, 0.367758333), (115.34,
    0.369611111), (116.48, 0.371444444), (117.627, 0.373258333), (118.781,
    0.375052778), (119.942, 0.376827778), (121.11, 0.378583333), (122.285,
    0.380319444), (123.467, 0.382036111), (124.656, 0.383733333), (125.852,
    0.385411111), (127.055, 0.387069444), (128.265, 0.388708333), (129.482,
    0.390327778), (130.706, 0.391927778), (131.937, 0.393508333), (133.175,
    0.395069444), (134.42, 0.396611111), (135.672, 0.398133333), (136.931,
    0.399636111), (138.197, 0.401119444), (139.47, 0.402583333), (140.75,
    0.404027778), (142.037, 0.405452778), (143.331, 0.406858333), (144.632,
    0.408244444), (145.94, 0.409611111), (147.255, 0.410958333), (148.577,
    0.412286111), (149.906, 0.413594444), (151.242, 0.414883333), (152.585,
    0.416152778), (153.935, 0.417402778), (155.292, 0.418633333), (156.656,
    0.419844444), (158.027, 0.421036111), (159.405, 0.422208333), (160.79,
    0.423361111), (162.182, 0.424494444), (163.581, 0.425608333), (164.987,
    0.426702778), (166.4, 0.427777778), (167.82, 0.428833333), (169.247,
    0.429869444), (170.681, 0.430886111), (172.122, 0.431883333), (173.57,
    0.432861111), (175.025, 0.433819444), (176.487, 0.434758333), (177.956,
    0.435677778), (179.432, 0.436577778), (180.915, 0.437458333), (182.405,
    0.438319444), (183.902, 0.439161111), (185.406, 0.439983333), (186.917,
    0.440786111), (188.435, 0.441569444), (189.96, 0.442333333), (191.492,
    0.443077778), (193.031, 0.443802778), (194.577, 0.444508333), (196.13,
    0.445194444), (197.69, 0.445861111), (199.257, 0.446508333)))


mdb.models['Model-1'].HomogeneousSolidSection(name='Steel', material='Steel',
    thickness=None)
mdb.models['Model-1'].HomogeneousSolidSection(name='PTEE', material='PTEE',
    thickness=None)
# ################################赋予材料#################################
p = mdb.models['Model-1'].parts['bottom']
c = p.cells
cells = c.getSequenceFromMask(mask=('[#f ]', ), )
region = regionToolset.Region(cells=cells)
p = mdb.models['Model-1'].parts['bottom']
p.SectionAssignment(region=region, sectionName='Steel', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION)


p = mdb.models['Model-1'].parts['core']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['core']
c = p.cells
cells = c.getSequenceFromMask(mask=('[#ff ]', ), )
region = regionToolset.Region(cells=cells)
p = mdb.models['Model-1'].parts['core']
p.SectionAssignment(region=region, sectionName='Steel', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION)


p = mdb.models['Model-1'].parts['top']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['top']
c = p.cells
cells = c.getSequenceFromMask(mask=('[#f ]', ), )
region = regionToolset.Region(cells=cells)
p = mdb.models['Model-1'].parts['top']
p.SectionAssignment(region=region, sectionName='Steel', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION)


p = mdb.models['Model-1'].parts['slider_bottom']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['slider_bottom']
c = p.cells
cells = c.getSequenceFromMask(mask=('[#f ]', ), )
region = regionToolset.Region(cells=cells)
p = mdb.models['Model-1'].parts['slider_bottom']
p.SectionAssignment(region=region, sectionName='PTEE', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION)


p = mdb.models['Model-1'].parts['slider_top']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['slider_top']
c = p.cells
cells = c.getSequenceFromMask(mask=('[#f ]', ), )
region = regionToolset.Region(cells=cells)
p = mdb.models['Model-1'].parts['slider_top']
p.SectionAssignment(region=region, sectionName='PTEE', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION)

# #############################TIMEPOINTS###############################
mdb.models['Model-1'].fieldOutputRequests['F-Output-1'].setValues(variables=(
    'S', 'MISES', 'PE', 'LE', 'U', 'V', 'RF', 'CSTRESS', 'CDISP', 'CFORCE', 'CSTATUS'))
mdb.models['Model-1'].historyOutputRequests['H-Output-1'].setValues(variables=(
    'ALLAE', 'ALLIE', 'ALLKE', 'ALLWK'), numIntervals=200)
mdb.models['Model-1'].TimePoint(name='TimePoints-1', points=((0.0, ), (0.1, ),
    (0.2, ), (0.3, ), (0.4, ), (0.5, )))
mdb.models['Model-1'].TimePoint(name='TimePoints-3',points=((0.0, ), (0.05, ),
    (0.1, ), (0.15, ), (0.2, ), (0.25, ), (0.3, ), (0.35, ), (0.4, ), (0.45, ),
    (0.5, ), (0.55, ), (0.6, ), (0.65, ), (0.7, ), (0.75, ), (0.8, ), (0.85, ),
    (0.9, ), (0.95, ), (1.0, ), (1.05, ), (1.1, ), (1.15, ), (1.2, ), (1.25, ),
    (1.3, ), (1.35, ), (1.4, ), (1.45, ), (1.5, ), (1.55, ), (1.6, ), (1.65, ),
    (1.7, ), (1.75, ), (1.8, ), (1.85, ), (1.9, ), (1.95, ), (2.0, ), (2.05, ),
    (2.1, ), (2.15, ), (2.2, ), (2.25, ), (2.3, ), (2.35, ), (2.4, ), (2.45, ),
    (2.5, ), (2.55, ), (2.6, ), (2.65, ), (2.7, ), (2.75, ), (2.8, ), (2.85, ),
    (2.9, ), (2.95, ), (3.0, ), (3.05, ), (3.1, ), (3.15, ), (3.2, ), (3.25, ),
    (3.3, ), (3.35, ), (3.4, ), (3.45, ), (3.5, ), (3.55, ), (3.6, ), (3.65, ),
    (3.7, ), (3.75, ), (3.8, ), (3.85, ), (3.9, ), (3.95, ), (4.0, ), (4.05, ),
    (4.1, ), (4.15, ), (4.2, ), (4.25, ), (4.3, ), (4.35, ), (4.4, ), (4.45, ),
    (4.5, ), (4.55, ), (4.6, ), (4.65, ), (4.7, ), (4.75, ), (4.8, ), (4.85, ),
    (4.9, ), (4.95, ), (5.0, )))

mdb.models['Model-1'].fieldOutputRequests['F-Output-1'].setValuesInStep(
    stepName='Step-1', timePoint='TimePoints-1')
mdb.models['Model-1'].fieldOutputRequests['F-Output-1'].setValuesInStep(
    stepName='Step-2', timePoint='TimePoints-3')

# #################################接触################################

mdb.models['Model-1'].ContactProperty('IntProp-1')
mdb.models['Model-1'].interactionProperties['IntProp-1'].TangentialBehavior(
    formulation=PENALTY, directionality=ISOTROPIC, slipRateDependency=OFF,
    pressureDependency=OFF, temperatureDependency=OFF, dependencies=0, table=((
    mu, ), ), shearStressLimit=None, maximumElasticSlip=FRACTION,
    fraction=0.005, elasticSlipStiffness=None)
mdb.models['Model-1'].interactionProperties['IntProp-1'].NormalBehavior(
    pressureOverclosure=HARD, allowSeparation=ON,
    constraintEnforcementMethod=DEFAULT)
#: The interaction property "IntProp-1" has been created.


mdb.models['Model-1'].ContactProperty('IntProp-2')
mdb.models['Model-1'].interactionProperties['IntProp-2'].TangentialBehavior(
    formulation=PENALTY, directionality=ISOTROPIC, slipRateDependency=OFF,
    pressureDependency=OFF, temperatureDependency=OFF, dependencies=0, table=((
    0.2, ), ), shearStressLimit=None, maximumElasticSlip=FRACTION,
    fraction=0.005, elasticSlipStiffness=None)
mdb.models['Model-1'].interactionProperties['IntProp-2'].NormalBehavior(
    pressureOverclosure=HARD, allowSeparation=ON,
    constraintEnforcementMethod=DEFAULT)
#: The interaction property "IntProp-2" has been created.



mdb.models['Model-1'].ContactExp(name='Int-1', createStepName='Initial')
mdb.models['Model-1'].interactions['Int-1'].includedPairs.setValuesInStep(
    stepName='Initial', useAllstar=ON)
mdb.models['Model-1'].interactions['Int-1'].contactPropertyAssignments.appendInStep(
    stepName='Initial', assignments=((GLOBAL, SELF, 'IntProp-1'), ))
#: The interaction "Int-1" has been created.

a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['bottom-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#84180 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-1-bottom-1')
region1=a.surfaces['CP-1-bottom-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['slider_bottom-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#4488 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-1-slider_bottom-1')
region2=a.surfaces['CP-1-slider_bottom-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['core-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#4500000 #4 ]', ), )

a.Surface(side1Faces=side1Faces1, name='CP-3-core-1')
region3=a.surfaces['CP-3-core-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['slider_bottom-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#8860 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-3-slider_bottom-1')
region4=a.surfaces['CP-3-slider_bottom-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['core-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#14000 #9 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-4-core-1')
region5=a.surfaces['CP-4-core-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['slider_top-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#4450 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-4-slider_top-1')
region6=a.surfaces['CP-4-slider_top-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['top-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#81180 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-6-top-1')
region7=a.surfaces['CP-6-top-1']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['slider_top-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#8884 ]', ), )
a.Surface(side1Faces=side1Faces1, name='CP-6-slider_top-1')
region8=a.surfaces['CP-6-slider_top-1']

mdb.models['Model-1'].Tie(name='slider_core_1', main=region3,
    secondary=region4, positionToleranceMethod=COMPUTED, adjust=OFF,
    constraintEnforcement=SURFACE_TO_SURFACE)
mdb.models['Model-1'].Tie(name='slider_core_2', main=region5,
    secondary=region6, positionToleranceMethod=COMPUTED, adjust=OFF,
    constraintEnforcement=SURFACE_TO_SURFACE)

r11=mdb.models['Model-1'].rootAssembly.surfaces['CP-1-bottom-1']
r21=mdb.models['Model-1'].rootAssembly.surfaces['CP-1-slider_bottom-1']
r31=mdb.models['Model-1'].rootAssembly.surfaces['CP-6-slider_top-1']
r41=mdb.models['Model-1'].rootAssembly.surfaces['CP-6-top-1']
mdb.models['Model-1'].interactions['Int-1'].smoothingAssignments.appendInStep(
    stepName='Initial', assignments=((r11, SPHERICAL), (r21, SPHERICAL), (r31,
    SPHERICAL), (r41, SPHERICAL)))

# ####################加载点与约束点#########################
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['top-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#18240 ]', ), )
a.Surface(side1Faces=side1Faces1, name='TOP_surface')
#: The surface 'TOP_surface' has been created (4 faces).

a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['bottom-1'].faces
side1Faces1 = s1.getSequenceFromMask(mask=('[#41240 ]', ), )
a.Surface(side1Faces=side1Faces1, name='BOTTOM_surface')
#: The surface 'BOTTOM_surface' has been created (4 faces).
a = mdb.models['Model-1'].rootAssembly
v1 = a.instances['top-1'].vertices
a.ReferencePoint(point=v1[0])

a = mdb.models['Model-1'].rootAssembly
v1 = a.instances['bottom-1'].vertices
a.ReferencePoint(point=v1[1])

a = mdb.models['Model-1'].rootAssembly
r1 = a.referencePoints
refPoints1=(r1[23], )
region1=a.Set(referencePoints=refPoints1, name='bottom_couple')
a = mdb.models['Model-1'].rootAssembly
region2=a.surfaces['BOTTOM_surface']
mdb.models['Model-1'].Coupling(name='Constraint-5', controlPoint=region1,
    surface=region2, influenceRadius=WHOLE_SURFACE, couplingType=KINEMATIC,
    localCsys=None, u1=ON, u2=ON, u3=ON, ur1=ON, ur2=ON, ur3=ON)

a = mdb.models['Model-1'].rootAssembly
r1 = a.referencePoints
refPoints1=(r1[22], )
region1=a.Set(referencePoints=refPoints1, name='top_couple')
a = mdb.models['Model-1'].rootAssembly
region2=a.surfaces['TOP_surface']
mdb.models['Model-1'].Coupling(name='Constraint-6', controlPoint=region1,
    surface=region2, influenceRadius=WHOLE_SURFACE, couplingType=KINEMATIC,
    localCsys=None, u1=ON, u2=ON, u3=ON, ur1=ON, ur2=ON, ur3=ON)


# #############################加载与约束#################################
a = mdb.models['Model-1'].rootAssembly
region = a.sets['bottom_couple']
mdb.models['Model-1'].EncastreBC(name='BC-1', createStepName='Initial',
    region=region, localCsys=None)
mdb.models['Model-1'].SmoothStepAmplitude(name='Amp-1', timeSpan=STEP, data=((
    0.0, 0.0), (0.5, 1.0)))
a = mdb.models['Model-1'].rootAssembly
region = a.sets['top_couple']
mdb.models['Model-1'].ConcentratedForce(name='Load-1', createStepName='Step-1',
    region=region, cf2=-W_capacity*1000*0.6, amplitude='Amp-1', distributionType=UNIFORM,
    field='', localCsys=None)
mdb.models['Model-1'].SmoothStepAmplitude(name='Amp-2', timeSpan=STEP, data=((0.0, 0.0),(5.0, 1.0)))
a = mdb.models['Model-1'].rootAssembly
region = a.sets['bottom_couple']
mdb.models['Model-1'].DisplacementBC(name='BC-1', createStepName='Initial',
    region=region, u1=SET, u2=SET, u3=SET, ur1=SET, ur2=SET, ur3=SET,
    amplitude=UNSET, distributionType=UNIFORM, fieldName='', localCsys=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Step-1')
a = mdb.models['Model-1'].rootAssembly
region = a.sets['top_couple']
mdb.models['Model-1'].DisplacementBC(name='BC-2', createStepName='Initial',
    region=region, u1=0.0, u2=UNSET, u3=0.0, ur1=0.0, ur2=0.0, ur3=0.0,
    amplitude=UNSET, fixed=OFF, distributionType=UNIFORM, fieldName='',
    localCsys=None)
mdb.models['Model-1'].boundaryConditions['BC-2'].setValuesInStep(
    stepName='Step-2', u1=x_plate+50, amplitude='Amp-2')
#

mdb.Job(name=file_name, model='Model-1', description='',
    type=ANALYSIS, atTime=None, waitMinutes=0, waitHours=0, queue=None,
    memory=90, memoryUnits=PERCENTAGE, explicitPrecision=DOUBLE,
    nodalOutputPrecision=SINGLE, echoPrint=OFF, modelPrint=OFF,
    contactPrint=OFF, historyPrint=OFF, userSubroutine='', scratch='',
    resultsFormat=ODB, parallelizationMethodExplicit=DOMAIN, numDomains=8,
    activateLoadBalancing=False, numThreadsPerMpiProcess=1,
    multiprocessingMode=DEFAULT, numCpus=8)