""" This package contains a series of functions for Exploratory Data Analysis
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.manifold import TSNE
import os
from docx import Document
from docx.shared import Inches
from docx2pdf import convert as convert_to_pdf


def plotcat(df,path):
    """
    This function creates a report with the value counts and a bar plot for each categorical feature in the dataset

    Parameters
    ----------
    df : pandas DataFrame
        
    path : string (the path where you are going to save the report with the plots of categorical features)
        

    Returns None
    -------

    """
    
    doc = Document()
    pathimg=path+'IMG/'
    os.makedirs(pathimg, exist_ok=True)
    
    cols= df.select_dtypes(include=['category']).columns
    
    for col in cols:
            doc.add_heading(col,level=1)
            doc.add_paragraph(str(df[col].value_counts()))
            df[col].value_counts().plot(kind='bar')
            plt.tight_layout()
            imgpath=os.path.join(pathimg, f'{col}.png')
            df[col]=df[col].astype('category')
            plt.savefig(imgpath)
            print(imgpath)
            plt.close()
            doc.add_paragraph()
            doc.add_picture(imgpath, width=Inches(6))
            doc.add_page_break()
    word_path = os.path.join(path, f"Categorical features report.docx")
    doc.save(word_path)
    print(f"📝 Word saved at: {word_path}")
    try:
        pdf_path = word_path.replace(".docx", ".pdf")
        convert_to_pdf(word_path, pdf_path)
        print(f"📑 PDF saved: {pdf_path}")
    except Exception as e:
        print(f"⚠️ Could not convert to PDF: {e}")
            

def plot_tsne(df, path):
    """
    This function creates a report with the TSNE plot for each categorical feature with the categorical feature as hue

    Parameters
    ----------
    df : pandas Dataframe
        
    path : string 
           The path where you are going to save the report with the plots of categorical features.

    Returns None
    -------

    """

    colsselect= df.select_dtypes(include=['int']).columns
    df_select=df[colsselect]

    model = TSNE(learning_rate=50)
    features=model.fit_transform(df_select)

    df['x']=features[:,0]
    df['y']=features[:,1]


    doc = Document()
    pathimg=path+'/IMG/'
    os.makedirs(pathimg, exist_ok=True)
    cols= df.select_dtypes(include=['category']).columns
    
    for col in cols:    
        doc.add_heading(f'{col}',level=1)
        sns.scatterplot(x='x', y='y', hue=col, data=df)
        plt.tight_layout()
        imgpath=os.path.join(pathimg, f'{col}.png')
        df[col]=df[col].astype('category')
        plt.savefig(imgpath)
        print(imgpath)
        plt.close()
        doc.add_paragraph()
        doc.add_picture(imgpath, width=Inches(6))
        doc.add_page_break()
    word_path = os.path.join(path, f"TSNE and features plot report.docx")
    doc.save(word_path)
    print(f"📝 Word saved at: {word_path}")
    try:
        pdf_path = word_path.replace(".docx", ".pdf")
        convert_to_pdf(word_path, pdf_path)
        print(f"📑 PDF saved: {pdf_path}")
    except Exception as e:
        print(f"⚠️ Could not convert to PDF: {e}")


def timeanalysis(df, unit):
    """
    Creates and displays a lineplot for the selected time unit

    Parameters
    ----------
    df : pandas DataFrame
        
    unit : {'year', 'month', 'year-month'}
        

    Returns None
    -------

    """
    ##This function calculates and plots the sales by period according to the unit passed as parameter
    if unit=='month':
        unit='Mo Sold'
    elif unit=='year':
        unit='Yr Sold'
    elif unit=='year-month':
        unit='year-month'
    else:
        print('Invalid unit, please select "month" or "year"')
    dftime = pd.DataFrame(df[unit].value_counts())
    dftime.sort_values(unit, inplace=True)
    print(dftime)
    dftime.plot()
    plt.show()


def convertcols(df, originaltype, targettype):
    """
    This function converts columns by types according to parameters

    Parameters
    ----------
    df : pandas DataFrame
        
    originaltype : string 
                   The original type
                   
    targettype : string 
                 The target type
        

    Returns None
    -------

    """
    
    cols= df.select_dtypes(include=[originaltype]).columns
    i=0
    for col in cols:
        df[col]=df[col].astype(targettype)
        i+=1
    print(f'{i} conversions from {originaltype} to {targettype}')

def checknulls(df):
    """
    Checks how many columns exists with NaN in a DataFrame. It´s usefull for datasets with several columns

    Parameters
    ----------
    df : pandas DataFrame
        

    Returns i (number of columns with NaN), nancols (list of the columns with NaN)
    -------

    """
    i=0
    nancols = []
    for col in df.columns:
        if df[col].isna().sum()>0:
            nancols.append(col)
            print(col, type(col))
            i+=1
    print(f'{i} features with null values (NaN)')
    
    return i, nancols
                                
