"""Rebuild report figures from recorded CSVs and unchanged prediction panels."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image

ROOT = Path(__file__).parent
F = ROOT / 'figures'
D = ROOT / 'data'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,
    'axes.spines.right':False,'pdf.fonttype':42,'savefig.bbox':'tight'})
COLORS = ['#7b8794','#2563a6','#c76521']
NAMES = ['baseline','improved','lighting_only']
LABELS = ['Baseline','Combined','Lighting only']
df = pd.read_csv(D/'results.csv')

fig,ax=plt.subplots(figsize=(7.2,2.65))
conditions=['TUT_clean','DeepCrack_unseen','TUT_lowlight','TUT_shadow','TUT_noise']
x=np.arange(5)
for j,(name,label,color) in enumerate(zip(NAMES,LABELS,COLORS)):
    values=df[df.model==name].set_index('condition').loc[conditions,'F1'].values
    bars=ax.bar(x+(j-1)*.24,values,.23,label=label,color=color)
    for bar,v in zip(bars,values):ax.text(bar.get_x()+bar.get_width()/2,v+.012,f'{v:.3f}',ha='center',fontsize=7)
ax.set_xticks(x,['TUT clean','DeepCrack\n(unseen)','Low light','Shadow','Noise'])
ax.set_ylim(0,1.01);ax.set_ylabel('Pixel-level F1');ax.legend(ncol=3,loc='upper center',frameon=False)
ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
fig.tight_layout();fig.savefig(F/'f1_comparison.pdf');plt.close(fig)

fig,axes=plt.subplots(1,2,figsize=(7.2,2.45))
for name,label,color in zip(NAMES,LABELS,COLORS):
    h=json.loads((D/(name+'_history.json')).read_text())
    axes[0].plot([r['epoch'] for r in h],[r['val_loss'] for r in h],label=label,color=color,lw=1.5)
    axes[1].plot([r['epoch'] for r in h],[r['val_F1'] for r in h],label=label,color=color,lw=1.5)
axes[0].set_ylabel('Clean validation loss');axes[1].set_ylabel('Clean validation F1')
for ax in axes:
    ax.set_xlabel('Epoch');ax.grid(alpha=.15)
axes[0].legend(fontsize=7,frameon=False)
fig.tight_layout();fig.savefig(F/'validation_curves.pdf');plt.close(fig)

fig,ax=plt.subplots(figsize=(7.2,2.8));ax.set_xlim(0,10);ax.set_ylim(-.42,4);ax.axis('off')
def box(x,y,w,h,text,color='#eaf1f9',size=9):
    p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.06,rounding_size=0.08',
        edgecolor='#64748b',facecolor=color,lw=.8);ax.add_patch(p)
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=size)
def arrow(a,b):ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=9,lw=.9,color='#475569'))
box(.08,1.47,1.35,.85,'TUT train\n987 images')
for y,text,color in [(2.72,'Baseline\nNo augmentation','#edf0f3'),(1.47,'Combined\n4 corruption families','#e7f0fb'),(.22,'Lighting only\nLow light + shadow','#fff0e3')]:
    box(1.92,y,2.05,.85,text,color);arrow((1.43,1.9),(1.92,y+.425))
    box(4.37,y,1.7,.85,'Same SCRWKV\n26 epochs',color);arrow((3.97,y+.425),(4.37,y+.425))
box(6.55,1.47,1.55,.85,'Best clean\nvalidation mIoU\n139 images',size=8.5)
for y in [3.145,1.895,.645]:arrow((6.07,y),(6.55,1.895))
box(8.58,1.22,1.3,1.35,'Freeze weights\n\nTUT test: 282\nDeepCrack: 237',size=8)
arrow((8.1,1.895),(8.58,1.895))
ax.text(5,-.32,'DeepCrack is never used for training, checkpoint selection, or threshold tuning.',
    ha='center',va='bottom',fontsize=8,color='#334155')
fig.tight_layout(pad=.2);fig.savefig(F/'methodology.pdf');plt.close(fig)

# Retain original pixel panels; take the first two sorted examples per condition.
# Coordinates refer to the saved 1800 x 1440 Matplotlib grids. No prediction/mask is altered.
fig,axes=plt.subplots(4,5,figsize=(7.2,6.1))
xs=[(37,339),(393,695),(749,1051),(1106,1408),(1462,1764)]
ys=[(84,386),(430,732)]
for block,filename in enumerate(['TUT_lowlight_three_models.png','DeepCrack_unseen_three_models.png']):
    img=Image.open(F/filename).convert('RGB')
    assert img.size==(1800,1440)
    for i,(y0,y1) in enumerate(ys):
        for j,(x0,x1) in enumerate(xs):
            axes[block*2+i,j].imshow(np.asarray(img.crop((x0,y0,x1,y1))))
            axes[block*2+i,j].set_xticks([]);axes[block*2+i,j].set_yticks([])
            for spine in axes[block*2+i,j].spines.values():spine.set_visible(False)
            if i==0:axes[block*2+i,j].set_title(['Input','Ground truth','Baseline','Combined','Lighting only'][j],fontsize=8)
        axes[block*2+i,0].set_ylabel(('Low light' if block==0 else 'DeepCrack')+' '+str(i+1),fontsize=8)
fig.tight_layout(pad=.4,h_pad=.6,w_pad=.3)
fig.savefig(F/'qualitative_selected.pdf',dpi=220);plt.close(fig)
print('Report figures generated from verified experimental files.')
