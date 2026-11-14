"""Original, deterministic teaching plots for the MA Beamer presentation.

These plots illustrate mechanisms only, not reproduced paper data, experiments,
algorithmic reconstruction accuracy, or claimed practical throughput improvements.

Channel: static, narrowband, far-field, ideal isotropic three-path complex field.
All plotted powers use one maximum over x/lambda in [-2,2]. Acquisition shows the
same known power curve and seven noiseless observations; no interpolation or
reconstruction algorithm is run. Actual CSI acquisition normally needs complex
channel information, rather than power alone.

Sensing: six ideal isotropic uncoupled elements, far-field steering vectors,
broadside angle reference zero. Plots show squared normalized steering-vector
inner products, not CRB, MSE, optimized designs, or measured performance.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'figures'
OUT.mkdir(parents=True, exist_ok=True)
INK='#21384A'; RED='#9E1B32'; TEAL='#087E8B'; MUTED='#657483'; LIGHT='#E9EEF2'
FONT='DejaVu Sans'
plt.rcParams.update({'font.family':FONT, 'font.size':12,
 'axes.labelsize':12, 'axes.titlesize':13, 'xtick.labelsize':11,
 'ytick.labelsize':11, 'axes.edgecolor':MUTED, 'axes.labelcolor':INK,
 'text.color':INK, 'xtick.color':MUTED, 'ytick.color':MUTED,
 'axes.spines.top':False, 'axes.spines.right':False, 'axes.unicode_minus':False,
 'axes.linewidth':.7, 'pdf.fonttype':42, 'ps.fonttype':42,
 'savefig.facecolor':'white', 'figure.facecolor':'white', 'mathtext.fontset':'dejavusans'})


def channel(x):
    directions=np.array([-.9,.25,.8])
    gains=np.array([1,.75*np.exp(.8j),.5*np.exp(-1.2j)])
    return np.exp(2j*np.pi*np.asarray(x)[...,None]*directions)@gains

x=np.linspace(-2,2,2401)
power_raw=np.abs(channel(x))**2
norm=power_raw.max()
power=power_raw/norm
sample_x=np.array([-1.88,-1.2,-.63,-.11,.62,1.15,1.84])
sample_power=np.abs(channel(sample_x))**2/norm
best=int(np.argmax(power)); bx=float(x[best]); fixed=-1.2
fp=float(np.abs(channel(fixed))**2/norm)
assert np.all(np.isfinite(power))
assert np.all((power>=0)&(power<=1+1e-12))


def finish(fig, name):
    fig.savefig(OUT/f'{name}.pdf')
    fig.savefig(OUT/f'{name}.png',dpi=170)
    plt.close(fig)


def style_axis(ax, short=False):
    ax.grid(axis='y',color=LIGHT,lw=.7)
    ax.set_axisbelow(True)
    ax.tick_params(length=3,pad=4)
    ax.set(xlim=(-2,2),ylim=(0,1.18),xticks=[-2,-1,0,1,2],yticks=[0,.5,1])
    ax.set_xlabel(r'Position $x/\lambda$',labelpad=5)


def draw_position():
    fig,ax=plt.subplots(figsize=(6,3))
    fig.subplots_adjust(left=.13,right=.97,bottom=.22,top=.91)
    style_axis(ax)
    ax.plot(x,power,color=TEAL,lw=2)
    ax.fill_between(x,power,color=TEAL,alpha=.06)
    ax.set_ylabel('Normalized power',labelpad=7)
    ax.scatter([fixed],[fp],s=47,color=MUTED,zorder=5)
    ax.scatter([bx],[1],s=64,color=RED,zorder=5)
    ax.vlines([fixed,bx],0,[fp,1],colors=[MUTED,RED],linestyles=':',lw=1)
    ax.annotate('Fixed position',xy=(fixed,fp),xytext=(-1.9,.16),fontsize=12,
                arrowprops={'arrowstyle':'-','color':MUTED,'lw':.9})
    ax.annotate('Best in region',xy=(bx,1),xytext=(.20,1.11),ha='center',fontsize=12,color=RED,
                arrowprops={'arrowstyle':'-','color':RED,'lw':.9})
    finish(fig,'channel_position')


def draw_acquisition():
    fig,axs=plt.subplots(1,2,figsize=(6.4,2.0),sharey=True)
    fig.subplots_adjust(left=.1,right=.985,bottom=.29,top=.84,wspace=.25)
    for ax in axs:
        style_axis(ax)
        ax.set_ylim(0,1.12)
        ax.set_xlabel(r'$x/\lambda$',labelpad=2)
        ax.tick_params(labelsize=10,pad=2,length=2)
    axs[0].set_ylabel('Normalized power',fontsize=11,labelpad=3)
    axs[0].plot(x,power,color=TEAL,lw=1.8)
    axs[0].set_title('Known spatial response',fontsize=12,pad=7)
    axs[1].scatter(sample_x,sample_power,s=28,color=RED,zorder=4)
    axs[1].vlines(sample_x,0,sample_power,color=RED,lw=.8,alpha=.3)
    axs[1].set_title('7 measured positions',fontsize=12,pad=7)
    axs[1].text(.5,.88,'Other positions unknown',transform=axs[1].transAxes,
                ha='center',fontsize=11,color=MUTED)
    finish(fig,'acquisition')


def correlation(pos,angles):
    return np.abs(np.mean(np.exp(2j*np.pi*np.sin(np.deg2rad(angles))[...,None]*pos),axis=-1))**2


def draw_sensing():
    arrays=[np.arange(6)*.5,np.arange(6)*1.6,np.array([0,.65,2.05,3.45,5.85,8])]
    names=['Compact uniform','Sparse uniform','Nonuniform example']
    colors=[MUTED,RED,TEAL]
    angles=np.linspace(-80,80,6401)
    ambiguity=float(np.rad2deg(np.arcsin(1/1.6)))
    assert all(np.isclose(correlation(a,np.array([0]))[0],1) for a in arrays)
    assert np.isclose(correlation(arrays[1],np.array([ambiguity]))[0],1)
    assert np.ptp(arrays[1])==np.ptp(arrays[2])==8
    irregular_ambiguity=float(correlation(arrays[2],np.array([ambiguity]))[0])
    assert irregular_ambiguity<.999
    fig=plt.figure(figsize=(9,3.2))
    grid=fig.add_gridspec(2,3,left=.075,right=.985,bottom=.18,top=.80,
                         hspace=.58,wspace=.25,height_ratios=[.43,1.6])
    axes=[]
    for i,(pos,name,col) in enumerate(zip(arrays,names,colors)):
        a=fig.add_subplot(grid[0,i])
        a.plot([0,8],[0,0],color=LIGHT,lw=2)
        a.scatter(pos,np.zeros(6),color=col,s=29,zorder=3)
        a.set(xlim=(-.3,8.3),ylim=(-.8,.8),xticks=[],yticks=[])
        for sp in a.spines.values():sp.set_visible(False)
        a.set_title(f'{name}\n'+r'$D='+f'{np.ptp(pos):g}'+r'\lambda$',fontsize=11,pad=5)
        a.text(.98,-.12,r'$0\quad\longrightarrow\quad8\lambda$',transform=a.transAxes,
               ha='right',va='top',fontsize=10,color=MUTED)
        ax=fig.add_subplot(grid[1,i]);axes.append(ax)
        v=correlation(pos,angles)
        assert np.all((v>=0)&(v<=1+1e-12))
        ax.plot(angles,v,color=col,lw=1.9)
        ax.set(xlim=(-80,80),ylim=(0,1.30),xticks=[-60,0,60],yticks=[0,.5,1])
        ax.set_xlabel('Angle / deg',labelpad=4,fontsize=11)
        ax.tick_params(labelsize=10,pad=3,length=2)
        ax.grid(axis='y',color=LIGHT,lw=.7)
        if i:ax.set_yticklabels([])
    axes[0].set_ylabel('Steering similarity',fontsize=12,labelpad=7)
    axes[0].text(.04,.90,'Wider main peak',transform=axes[0].transAxes,fontsize=10,color=MUTED)
    axes[1].scatter([-ambiguity,ambiguity],[1,1],s=18,color=RED,zorder=4)
    axes[1].text(.5,.95,'Ambiguous peaks',transform=axes[1].transAxes,fontsize=10,ha='center',color=RED)
    axes[2].text(.04,.90,'Changed sidelobes',transform=axes[2].transAxes,fontsize=10,color=TEAL)
    finish(fig,'sensing')
    return {'sparse_ambiguity_deg':ambiguity,'sparse_correlation_at_ambiguity':1.,
            'irregular_correlation_at_ambiguity':irregular_ambiguity}


def draw_tradeoff():
    # Qualitative concept only: relaxing an upper-bound constraint expands the
    # feasible set. No paper data, fitted model, or numerical scale is asserted.
    fig,ax=plt.subplots(figsize=(4.2,2.0))
    fig.subplots_adjust(left=.16,right=.97,bottom=.31,top=.95)
    t=np.linspace(.08,.94,300)
    v=.18+.7*(1-np.exp(-3*t))
    ax.plot(t,v,color=TEAL,lw=2)
    left=.14;right=.87
    ly=.18+.7*(1-np.exp(-3*left));ry=.18+.7*(1-np.exp(-3*right))
    ax.scatter([left,right],[ly,ry],s=27,color=[RED,TEAL],zorder=4)
    ax.annotate('Stricter sensing',xy=(left,ly),xytext=(.03,.8),fontsize=10,color=RED,
                arrowprops={'arrowstyle':'-','color':RED,'lw':.8})
    ax.annotate('Looser sensing bound',xy=(right,ry),xytext=(.36,.25),fontsize=10,color=TEAL,
                arrowprops={'arrowstyle':'-','color':TEAL,'lw':.8})
    ax.set(xlim=(0,1),ylim=(0,1),xticks=[],yticks=[])
    ax.set_xlabel(r'Allowed CRB bound $\eta$',fontsize=11,labelpad=7)
    ax.set_ylabel('Comm. objective',fontsize=11,labelpad=7)
    finish(fig,'tradeoff')


if __name__=='__main__':
    draw_position();draw_acquisition();sense=draw_sensing();draw_tradeoff()
    checks={'model':'static ideal far-field narrowband three-path teaching model',
            'power_normalizer':float(norm),'best_position_wavelengths':bx,
            'fixed_position_wavelengths':fixed,'fixed_normalized_power':fp,
            'power_min':float(power.min()),'power_max':float(power.max()),
            'measured_positions_count':len(sample_x),'reconstruction_algorithm_run':False,
            **sense}
    (OUT/'model_checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(checks,ensure_ascii=False,indent=2))
