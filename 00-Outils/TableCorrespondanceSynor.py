# -*- coding: utf-8 -*-
"""
-------------------------------------------------------------------------------------------------------------
                              Copyright (C) 2022-2030 Yann Parot, IRAP Toulouse.
-------------------------------------------------------------------------------------------------------------
                              This file is part of the ATHENA X-IFU DRE Synor scripts.

                              Synor scripts are free software: you can redistribute it and/or modify
                              it under the terms of the GNU General Public License as published by
                              the Free Software Foundation, either version 3 of the License, or
                              (at your option) any later version.

                              This program is distributed in the hope that it will be useful,
                              but WITHOUT ANY WARRANTY; without even the implied warranty of
                              MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
                              GNU General Public License for more details.

                              You should have received a copy of the GNU General Public License
                              along with this program.  If not, see <https://www.gnu.org/licenses/>.
-------------------------------------------------------------------------------------------------------------
    email                     yann.parot@cnrs.fr
    @file                     TableCorrespondanceSynor.py
-------------------------------------------------------------------------------------------------------------
    @details

    This python script create the correspondance table needed by the Synor Tester to associate its physical
    addresses to specific connectors.
    An excel file containing the Synor wiring has to be provided. This wiring is then mapped to human
    understandable pin names.

-------------------------------------------------------------------------------------------------------------
"""

import pandas as pd
from tkinter import Tk
from tkinter.filedialog import askopenfilename,asksaveasfilename
from datetime import datetime
from pathlib import Path

class SYNOR:

    def __init__(self):
        "Dictionnaire type connector pin : Synor Adress"
        self._Aside_connector={}
        self._Bside_connector={}
        self._author = ""
        self._description=""
        
    
    def SetAuthor(self,author):
        self._author = author
        
    def AddDescription(self,description):
        self._description = description
        
    def LoadSYNORWiringTable(self):
        """
        Charge la table de câblage de la synor enregistrée en excel: liste des adresses de la Synor vs Harnais de tests

        Returns
        -------
        None.

        """
        root=Tk()
        root.lift()
        root.withdraw()
        filename = askopenfilename(filetypes=[('excel files','*.xls*')],parent=root)
        if not filename:
            print("No file selected")
            return
        df=pd.read_excel(io=filename)
        
        "Construction des 2 tables de correspondance"
        
        JA_table=df.loc[:,[df.columns[3],df.columns[0]]]
        JB_table=df.loc[:,[df.columns[4],df.columns[0]]]
        
        "On enlève les NaN"
        JA_table = JA_table.dropna()
        JB_table = JB_table.dropna()
        
        
        self._Aside_connector=JA_table.set_index(JA_table.columns[0])[JA_table.columns[1]].to_dict()
        self._Bside_connector=JB_table.set_index(JB_table.columns[0])[JB_table.columns[1]].to_dict()
        
        
        
    def WriteCorrespondanceTable(self,NameA,NpinA,NameB,NpinB):
        """
        Ecrit le fichier de transcodage de la synor pour rendre les programmes/rapports de test plus lisibles

        Parameters
        ----------
        NameA : string
            Nom du connecteur branché côté JA.
        NpinA : int
            Nombre de contacts du connecteur branché côté JA.
        NameB : string
            Nom du connecteur branché côté JB.
        NpinB : int
            Nombre de contacts du connecteur branché côté JA.

        Returns
        -------
        None.

        """
        root=Tk()
        root.lift()
        root.withdraw()
        filename = asksaveasfilename(filetypes=[('Winpass5000 correspondance table file','*.COR5')],parent=root)
        if not filename:
            print("No file selected")
            return

        if not filename.lower().endswith('.cor5'):
            filename = filename+'.COR5'

        filepath = Path(filename)
        fs=open(filepath.absolute(),'w')
        
        # Récupérer la date du jour
        date_du_jour = datetime.now()

        # Formater la date au format dd/mm/YYYY
        date_formatee = date_du_jour.strftime("%d/%m/%Y")
        
        fs.write("{$INFORMATION}\nNom: "+filepath.stem+"\nVersion: 1.0\nAuteur: "+self._author+"\nCréé le: "+date_formatee+"\nModifié le: \nDescription: "+self._description+"\n{$DOCUMENT}\n{$DELIMITEUR1=}\n{$DELIMITEUR2=}\n{$INTERFACE=}\n{$CORRESPONDANCE}\n")
        
        fs.write("\n//Transcodage de "+NameA+" sur JA\n")        
        for i in range(1,NpinA+1):
            out="("+NameA+"-"+str(i).zfill(2)+")=["+str(self._Aside_connector[i])+"]\n"
            fs.write(out)

        fs.write("\n//Transcodage de "+NameB+" sur JB\n")        
        for i in range(1,NpinB+1):
            out="("+NameB+"-"+str(i).zfill(2)+")=["+str(self._Bside_connector[i])+"]\n"
            fs.write(out)
        #Il faudrait ajouter les blindages qui sont d'ailleurs à enlever de la liste de base.
        fs.close()
        

# Use case example
if __name__ == "__main__":       
    a = SYNOR()
    a.SetAuthor("Yann PAROT")
    a.AddDescription("Table de correspondance pour le harnais EGSE 2 XIFU revision B")
    a.LoadSYNORWiringTable()
    a.WriteCorrespondanceTable('P961', 15,'J61*', 15)