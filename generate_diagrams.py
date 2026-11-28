import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = "d:/NextJs/SIS"

def draw_system_architecture(filepath):
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Background
    fig.patch.set_facecolor('#ffffff')

    # Title
    ax.text(50, 96, "MyScholar - High-Level System Architecture", 
            ha='center', va='center', fontsize=15, fontweight='bold', color='#0f172a')
    
    # Layer 1: Client Layer
    rect_client = patches.FancyBboxPatch((10, 77), 80, 14, boxstyle="round,pad=1.5,rounding_size=2",
                                         facecolor='#eff6ff', edgecolor='#3b82f6', linewidth=2)
    ax.add_patch(rect_client)
    ax.text(50, 85, "Client Layer (Presentation Tier)", ha='center', va='center', fontsize=12, fontweight='bold', color='#1e3a8a')
    ax.text(50, 80, "Next.js 16 Client Components (React 19) • Dynamic Theme Engine • Auto-scroll Report View", 
            ha='center', va='center', fontsize=9.5, color='#334155')

    # Arrow Down
    ax.annotate("", xy=(50, 67), xytext=(50, 77),
                arrowprops=dict(arrowstyle="<->", color='#2563eb', lw=2.5))
    ax.text(54, 72, "HTTPS / JSON REST", fontsize=9, fontweight='semibold', color='#2563eb')

    # Layer 2: Next.js Backend & Application Tier
    rect_server = patches.FancyBboxPatch((8, 26), 84, 41, boxstyle="round,pad=1.5,rounding_size=2",
                                         facecolor='#f8fafc', edgecolor='#0f172a', linewidth=2)
    ax.add_patch(rect_server)
    ax.text(50, 63, "Application & Processing Tier (Next.js 16 App Router)", ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

    # Boxes inside Server
    sub_modules = [
        ("Authentication & Auth Guards\n(JWT Cookies + Bcrypt)", 13, 44, 22, 14, '#e0f2fe', '#0284c7'),
        ("Zod Runtime Schema\nValidation & Sanitization", 39, 44, 22, 14, '#fef3c7', '#d97706'),
        ("Deductive Scoring Engine\n(100 Pts - Inverted Deductions)", 65, 44, 22, 14, '#f3e8ff', '#9333ea'),
        ("Deterministic Heuristic Engine\n(Domain, Email, TLD & Fee Rules)", 22, 28, 26, 12, '#ecfdf5', '#059669'),
        ("AI Orchestrator\n(Google Gemini Integration)", 52, 28, 26, 12, '#fee2e2', '#dc2626')
    ]
    for text, x, y, w, h, bg, border in sub_modules:
        p = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.8,rounding_size=1",
                                   facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(p)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=8.5, fontweight='semibold', color='#0f172a')

    # Connections to external
    ax.annotate("", xy=(25, 12), xytext=(35, 26),
                arrowprops=dict(arrowstyle="<->", color='#059669', lw=2))
    ax.annotate("", xy=(75, 12), xytext=(65, 26),
                arrowprops=dict(arrowstyle="<->", color='#dc2626', lw=2))

    # External Storage
    p_db = patches.FancyBboxPatch((10, 2), 32, 10, boxstyle="round,pad=1,rounding_size=1.5",
                                  facecolor='#f1f5f9', edgecolor='#475569', linewidth=1.8)
    ax.add_patch(p_db)
    ax.text(26, 7, "User & Session Datastore\n(JSON / Memory DB)", ha='center', va='center', fontsize=9, fontweight='bold', color='#334155')

    # External AI Cloud
    p_ai = patches.FancyBboxPatch((58, 2), 32, 10, boxstyle="round,pad=1,rounding_size=1.5",
                                  facecolor='#fef2f2', edgecolor='#ef4444', linewidth=1.8)
    ax.add_patch(p_ai)
    ax.text(74, 7, "Google Gemini AI API\n(Cloud Intelligence)", ha='center', va='center', fontsize=9, fontweight='bold', color='#991b1b')

    plt.tight_layout()
    plt.savefig(filepath, format='png', bbox_inches='tight')
    plt.close()

def draw_dfd_0(filepath):
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 93, "Data Flow Diagram - Level 0 (Context Level)", 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#0f172a')

    # Entity: Student User
    p_user = patches.Rectangle((5, 38), 24, 24, facecolor='#eff6ff', edgecolor='#1d4ed8', linewidth=2)
    ax.add_patch(p_user)
    ax.text(17, 50, "Student / User\n(External Entity)", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#1e3a8a')

    # Process: 0.0 MyScholar System
    circle_sys = patches.Circle((50, 50), 16, facecolor='#ecfdf5', edgecolor='#059669', linewidth=2.5)
    ax.add_patch(circle_sys)
    ax.text(50, 52, "0.0", ha='center', va='center', fontsize=11, fontweight='bold', color='#065f46')
    ax.text(50, 46, "MyScholar\nIntegrity System", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#065f46')

    # Entity: Gemini AI
    p_ai = patches.Rectangle((71, 38), 24, 24, facecolor='#fef2f2', edgecolor='#b91c1c', linewidth=2)
    ax.add_patch(p_ai)
    ax.text(83, 50, "Google Gemini AI\n(External Cloud)", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#991b1b')

    # Flow 1: User -> System (Submit)
    ax.annotate("", xy=(34, 55), xytext=(29, 55),
                arrowprops=dict(arrowstyle="->", color='#2563eb', lw=2))
    ax.text(31.5, 59, "1. Scholarship\nData & URL", ha='center', va='bottom', fontsize=8, fontweight='semibold', color='#1e40af')

    # Flow 2: System -> User (Report)
    ax.annotate("", xy=(29, 45), xytext=(34, 45),
                arrowprops=dict(arrowstyle="->", color='#059669', lw=2))
    ax.text(31.5, 38, "4. Trust Score (0-100)\n& Verification Report", ha='center', va='top', fontsize=8, fontweight='semibold', color='#065f46')

    # Flow 3: System -> AI
    ax.annotate("", xy=(71, 55), xytext=(66, 55),
                arrowprops=dict(arrowstyle="->", color='#dc2626', lw=2))
    ax.text(68.5, 59, "2. Listing Metadata\n& Prompt", ha='center', va='bottom', fontsize=8, fontweight='semibold', color='#991b1b')

    # Flow 4: AI -> System
    ax.annotate("", xy=(66, 45), xytext=(71, 45),
                arrowprops=dict(arrowstyle="->", color='#d97706', lw=2))
    ax.text(68.5, 38, "3. Semantic Flags\n& Assessment", ha='center', va='top', fontsize=8, fontweight='semibold', color='#b45309')

    plt.tight_layout()
    plt.savefig(filepath, format='png', bbox_inches='tight')
    plt.close()

def draw_dfd_1(filepath):
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(50, 96, "Data Flow Diagram - Level 1 (Decomposed Core Pipeline)", 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#0f172a')

    # Entity: User
    p_user = patches.Rectangle((4, 76), 18, 14, facecolor='#eff6ff', edgecolor='#1d4ed8', linewidth=2)
    ax.add_patch(p_user)
    ax.text(13, 83, "User / Student", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1e3a8a')

    # Process 1.0: Input Validation
    c1 = patches.Circle((42, 83), 7.5, facecolor='#fef3c7', edgecolor='#d97706', linewidth=2)
    ax.add_patch(c1)
    ax.text(42, 84.5, "1.0", ha='center', va='center', fontsize=10, fontweight='bold', color='#92400e')
    ax.text(42, 80.5, "Zod Schema\nValidation", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#92400e')

    # User -> 1.0
    ax.annotate("", xy=(34.5, 83), xytext=(22, 83),
                arrowprops=dict(arrowstyle="->", color='#2563eb', lw=2))
    ax.text(28, 85.5, "Raw Input", ha='center', va='bottom', fontsize=8, color='#1e3a8a')

    # Process 2.0: Heuristic Engine
    c2 = patches.Circle((75, 83), 7.5, facecolor='#ecfdf5', edgecolor='#059669', linewidth=2)
    ax.add_patch(c2)
    ax.text(75, 84.5, "2.0", ha='center', va='center', fontsize=10, fontweight='bold', color='#065f46')
    ax.text(75, 80.5, "Heuristic\nRules Engine", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#065f46')

    # 1.0 -> 2.0
    ax.annotate("", xy=(67.5, 83), xytext=(49.5, 83),
                arrowprops=dict(arrowstyle="->", color='#059669', lw=2))
    ax.text(58.5, 85.5, "Validated Data", ha='center', va='bottom', fontsize=8, color='#065f46')

    # Process 3.0: AI Orchestrator
    c3 = patches.Circle((75, 50), 7.5, facecolor='#fee2e2', edgecolor='#dc2626', linewidth=2)
    ax.add_patch(c3)
    ax.text(75, 51.5, "3.0", ha='center', va='center', fontsize=10, fontweight='bold', color='#991b1b')
    ax.text(75, 47.5, "Gemini AI\nOrchestrator", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#991b1b')

    # 2.0 -> 3.0
    ax.annotate("", xy=(75, 57.5), xytext=(75, 75.5),
                arrowprops=dict(arrowstyle="->", color='#dc2626', lw=2))
    ax.text(76, 66.5, "Rule Flags +\nMetadata", ha='left', va='center', fontsize=8, color='#991b1b')

    # External Entity: Gemini
    p_gemini = patches.Rectangle((89, 43), 10, 14, facecolor='#fef2f2', edgecolor='#991b1b', linewidth=1.5)
    ax.add_patch(p_gemini)
    ax.text(94, 50, "Google\nGemini\nCloud", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#991b1b')

    # 3.0 <-> Gemini
    ax.annotate("", xy=(89, 52), xytext=(82.5, 52), arrowprops=dict(arrowstyle="->", color='#991b1b', lw=1.5))
    ax.annotate("", xy=(82.5, 48), xytext=(89, 48), arrowprops=dict(arrowstyle="->", color='#991b1b', lw=1.5))

    # Process 4.0: Deductive Scoring
    c4 = patches.Circle((42, 50), 7.5, facecolor='#f3e8ff', edgecolor='#9333ea', linewidth=2)
    ax.add_patch(c4)
    ax.text(42, 51.5, "4.0", ha='center', va='center', fontsize=10, fontweight='bold', color='#6b21a8')
    ax.text(42, 47.5, "Deductive\nScoring Engine", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#6b21a8')

    # 3.0 -> 4.0
    ax.annotate("", xy=(49.5, 50), xytext=(67.5, 50),
                arrowprops=dict(arrowstyle="->", color='#9333ea', lw=2))
    ax.text(58.5, 53, "Merged Red Flags\n(Critical/High/Med/Low)", ha='center', va='bottom', fontsize=7.5, color='#6b21a8')

    # Process 5.0: Report Viewport Synthesis
    c5 = patches.Circle((20, 25), 7.5, facecolor='#e0f2fe', edgecolor='#0284c7', linewidth=2)
    ax.add_patch(c5)
    ax.text(20, 26.5, "5.0", ha='center', va='center', fontsize=10, fontweight='bold', color='#0369a1')
    ax.text(20, 22.5, "Report UI\nSynthesis", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#0369a1')

    # 4.0 -> 5.0
    ax.annotate("", xy=(25, 30.5), xytext=(37, 44),
                arrowprops=dict(arrowstyle="->", color='#0284c7', lw=2))
    ax.text(33, 35, "Final Score (0-100) &\nCategory Deductions", ha='left', va='top', fontsize=7.5, color='#0369a1')

    # 5.0 -> User
    ax.annotate("", xy=(10, 76), xytext=(15, 32),
                arrowprops=dict(arrowstyle="->", color='#2563eb', lw=2))
    ax.text(7, 50, "Interactive Report\n(Auto-scroll Top View)", ha='right', va='center', fontsize=8, fontweight='semibold', color='#1e40af')

    # Data Store D1: Session / DB
    p_d1 = patches.Rectangle((45, 18), 35, 12, facecolor='#f8fafc', edgecolor='#64748b', linewidth=1.5, linestyle='--')
    ax.add_patch(p_d1)
    ax.text(62.5, 24, "D1: Verification History & Datastore", ha='center', va='center', fontsize=9, fontweight='bold', color='#334155')

    # 5.0 -> D1
    ax.annotate("", xy=(45, 24), xytext=(27.5, 24),
                arrowprops=dict(arrowstyle="->", color='#64748b', lw=1.5))
    ax.text(36, 26, "Log Record", ha='center', va='bottom', fontsize=8, color='#64748b')

    plt.tight_layout()
    plt.savefig(filepath, format='png', bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    draw_system_architecture(os.path.join(OUTPUT_DIR, "system_architecture.png"))
    draw_dfd_0(os.path.join(OUTPUT_DIR, "dfd_level_0.png"))
    draw_dfd_1(os.path.join(OUTPUT_DIR, "dfd_level_1.png"))
    print("All diagram images generated successfully!")
