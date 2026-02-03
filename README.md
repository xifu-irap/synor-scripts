# synor-scripts
Scripts for electrical tests of X-IFU DRE harnesses.

## Building a project

1. Open Winpass5000.
2. Enter Demo in the login field.
3. Select the Edition Tab.
4. Click on New in the Project Menu and create a new project.
5. Copy the content of the "03-Boîtes de dialogue" directory into the newly created Synor project directory.
6. Add an existing program file (\*.TES5) by right clicking on the project in the left Tab.
7. Add, if needed, a correspondance file (\*.COR5) by right clicking on the program file.
8. Repeat steps 6 & 7 for each program you want to add.

## Create a correspondance file using python

1. Import the module TableCorrespondanceSynor.py in a python script (It can also be run in standalone mode if needed).
2. Create a SYNOR instance.
3. Run the LoadSYNORWiringTable() method and select the excel file "Adressage SYNOR.xlsx".
4. Run the WriteCorrespondanceTable(NameA,NpinA,NameB,NpinB) method.
5. If needed adjust the correspondance table in Winpass5000.