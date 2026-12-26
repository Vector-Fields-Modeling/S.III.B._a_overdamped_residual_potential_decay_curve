import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# PLOT: Residual Potential Decay Curve (Thyratron Crowbar)
# Overdamped Circuit with Exponential Envelopes
# =============================================================================

# 1. Circuit physical parameters setup (Case 2)
V0 = 50.0               # Initial potential across electrodes (kV)
C2 = 10e-12             # Residual system capacitance without Leyden jars (F)
R2 = 100e6              # Massive safety current-limiting resistance (Ohm)
tau = (R2 * C2) * 1e3   # Characteristic time constant converted to ms (tau = 1.0 ms)

# 2. Time vector generation (millisecond scale)
t = np.linspace(0, 6, 1000)
V = V0 * np.exp(-t / tau)

# 3. Figure initialization following scientific publication standards
plt.rcParams['savefig.dpi'] = 300
plt.figure(figsize=(7, 4.5), dpi=100)
ax = plt.gca()

# 4. Plotting the main exponential function
ax.plot(t, V, color='#d62728', linewidth=2.5, label=r'$V(t) = V_0 \cdot e^{-t/\tau}$')

# 5. Evaluation and marking of analyzed singular points (1 ms, 3 ms, 5 ms)
points_t = [1.0, 3.0, 5.0]
points_V = [V0 * np.exp(-pt / tau) for pt in points_t]

for pt, pv in zip(points_t, points_V):
    # Plot physical node on the curve
    ax.plot(pt, pv, 'ko', markersize=6)
    # Annotate exact numerical value of residual voltage
    ax.annotate(f'{pv:.2f} kV', (pt, pv),
                textcoords="offset points",
                xytext=(10, 5),
                ha='left',
                fontsize=9,
                weight='bold',
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="gray", lw=0.5, alpha=0.8))

# 6. Plotting guide lines for the primary time constant (1 tau)
ax.axvline(x=1.0, color='gray', linestyle='--', alpha=0.7, linewidth=1.2)
ax.axhline(y=V0 * np.exp(-1), color='gray', linestyle='--', alpha=0.7, linewidth=1.2)

# 7. Aesthetic formatting and axis labels using LaTeX MathText
ax.set_title('Residual Potential Decay Curve\n(Thyratron Crowbar - Overdamped Circuit)',
             fontsize=10, pad=15, weight='bold')
ax.set_xlabel('Post-trigger time, $t$ (ms)', fontsize=10)
ax.set_ylabel('Residual voltage across electrodes, $V$ (kV)', fontsize=10)

# Strict limit adjustment to avoid dead margins
ax.set_xlim(-0.2, 6.0)
ax.set_ylim(-2, 55)

# Subtle academic grid configuration
ax.grid(True, which='both', linestyle=':', alpha=0.6)

legend = ax.legend(loc='upper right', fontsize=10, frameon=True, shadow=False)
frame = legend.get_frame()
frame.set_facecolor('#F5F5F5')  # Rectangle background color
frame.set_edgecolor('#757575')  # Rectangle border color

# 8. Margin optimization for export
plt.tight_layout()

# Display the plot in the VS Code interactive environment
plt.show()
