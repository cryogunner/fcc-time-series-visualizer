import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np
np.float=float
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()
import calendar

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv',
        parse_dates=['date'],   
        index_col='date')

# Clean data
bottom_view=df['value'].quantile(0.025)
top_view=df['value'].quantile(0.975)
df = df[(df['value']>=bottom_view)&(df['value']<=top_view)]


def draw_line_plot():
    # Draw line plot
    df_reset=df.reset_index()
    fig,ax=plt.subplots(figsize=(12,6))
    sns.lineplot(data=df_reset,x='date',y='value',color='orange')
    plt.xlabel('Date')
    plt.ylabel('Page Views')
    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar=df.copy()
    df_bar['year']=df_bar.index.year
    df_bar['month']=df_bar.index.month
    monthly_avg=df_bar.groupby(['year','month'])['value'].mean().reset_index(name='average daily values')
    monthly_avg['month_name']=monthly_avg['month'].apply(lambda x:calendar.month_name[x])
    order=list(calendar.month_name)[1:]

    # Draw bar plot

    fig,ax=plt.subplots(figsize=(12,6))
    sns.barplot(
        data=monthly_avg,
        x='year',
        y='average daily values',
        hue='month_name',
        hue_order=order
    )
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months',loc='upper left',bbox_to_anchor=(1,1),fontsize='small')

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    # Draw box plots (using Seaborn)
    fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,6))
    #yearly view
    sns.boxplot(
        data=df_box,
        x='year',
        y='value',
        ax=ax1,
        color= 'yellow'
    )
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    ax1.set_title('Year-wise Box Plot (Trend)')
    
    #monthly view
    sns.boxplot(
        data=df_box,
        x='month',
        y='value',
        ax=ax2,
        color='red',
        order=month_order
    )
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    ax2.set_title('Month-wise Box Plot (Seasonality)')


    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
