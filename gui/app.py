import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import sys
import os
from datetime import datetime
from reportlab.platypus import Image as RLImage

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from expert_system.engine import InteriorDesignExpert
    from expert_system.facts import RoomInfo
except ImportError as e:
    print(f"Import error: {e}")
    print("Please make sure the expert_system module is available")
    # Create dummy classes for testing
    class InteriorDesignExpert:
        def __init__(self):
            self.recommendations = []
            self.explanations = []
        def get_text(self, key): return key.replace('_', ' ').title()
        def set_language(self, lang): pass
        def reset(self): pass
        def declare(self, fact): pass
        def run(self): pass
    
    class RoomInfo:
        def __init__(self, **kwargs):
            for k, v in kwargs.items():
                setattr(self, k, v)

# PDF Export functionality
try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib.colors import HexColor
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
    from reportlab.lib import colors
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("ReportLab not available. PDF export functionality will be disabled.")
    print("Install with: pip install reportlab")

class InteriorDesignGUI:
    def __init__(self, root):
        self.root = root
        self.current_language = 'en'
        self.expert_system = InteriorDesignExpert()
        
        # Store all UI variables
        self.ui_vars = {}
        
        # Setup the complete UI
        self.setup_ui()
        self.configure_styles()
    
    def setup_ui(self):
        """Main UI setup method"""
        self.configure_window()
        self.create_header()
        self.create_main_layout()
    
    def configure_window(self):
        """Configure main window properties"""
        self.root.title(self.get_text('title'))
        self.root.geometry('1200x800')
        #self.root.state("zoomed");
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(True, True)
        # Window Icon :
        
        window_icon = tk.PhotoImage(file="assets/logo_.png")
        self.root.iconphoto(True , window_icon)
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1200 // 2)
        y = (self.root.winfo_screenheight() // 2) - (800 // 2)
        self.root.geometry(f'1200x800+{x}+{y}')
    
    def configure_styles(self):
        """Configure custom styles for ttk widgets"""
        style = ttk.Style()
        
        # Use default theme and configure existing styles
        try:
            style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
            style.configure('TLabelFrame', font=('Arial', 11, 'bold'))
            style.configure('TLabelFrame.Label', font=('Arial', 11, 'bold'))
            style.configure('Custom.TButton', font=('Arial', 10, 'bold'))
        except tk.TclError:
            pass
    
    def create_header(self):
        """Create the header section with language selection"""
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # # Title
        # title_label = tk.Label(
        #     header_frame, 
        #     text="🏠 Interior Design Expert System",
        #     font=('Arial', 16, 'bold'),
        #     fg='white',
        #     bg='#2c3e50'
        # )
        # title_label.pack(side='left', padx=20, pady=15)
        
        from PIL import Image, ImageTk
        # Load logo image (resize if needed)
        logo_img = Image.open("assets/logo_.png")
        logo_img = logo_img.resize((40, 40), Image.Resampling.LANCZOS)
        self.logo_photo = ImageTk.PhotoImage(logo_img)  # Save reference to prevent garbage collection

        # Create a frame for logo + text
        logo_frame = tk.Frame(header_frame, bg='#2c3e50')
        logo_frame.pack(side='left', padx=20, pady=10)

        # Logo image
        logo_label = tk.Label(logo_frame, image=self.logo_photo, bg='#2c3e50')
        logo_label.pack(side='left')

        # App title text
        title_text_label = tk.Label(
            logo_frame, 
            text="NASQ — Design smart. Live beautifully.",
            font=('Arial', 16, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_text_label.pack(side='left', padx=10)

        # Language selection
        lang_frame = tk.Frame(header_frame, bg='#2c3e50')
        lang_frame.pack(side='right', padx=20, pady=15)
        
        tk.Label(
            lang_frame, 
            text=self.get_text('language'), 
            font=('Arial', 9),
            fg='white',
            bg='#2c3e50'
        ).pack(side='left', padx=(0, 10))
        
        self.ui_vars['language'] = tk.StringVar(value='en')
        lang_combo = ttk.Combobox(
            lang_frame, 
            textvariable=self.ui_vars['language'],
            values=['en', 'ar'], 
            state='readonly', 
            width=8
        )
        lang_combo.pack(side='left')
        lang_combo.bind('<<ComboboxSelected>>', self.change_language)
    
    def create_main_layout(self):
        """Create the main layout with left panel and right panel"""
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left Panel - Input Forms
        left_panel = tk.Frame(main_container, bg='#f0f0f0')
        left_panel.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Right Panel - Results
        right_panel = tk.Frame(main_container, bg='#f0f0f0')
        right_panel.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        # Create input sections in left panel
        self.create_input_sections(left_panel)
        
        # Create results section in right panel
        self.create_results_section(right_panel)
        
        # Create action buttons at the bottom of left panel
        self.create_action_buttons(left_panel)
    
    def create_input_sections(self, parent):
        """Create organized input sections"""
        # Basic Information Section
        basic_frame = ttk.LabelFrame(
            parent, 
            text="🏠 Basic Information",
            padding=10
        )
        basic_frame.pack(fill='x', pady=(0, 10))
        
        # Create 2x2 grid for basic info
        basic_grid = tk.Frame(basic_frame, bg='white')
        basic_grid.pack(fill='x')
        
        # Row 1
        row1 = tk.Frame(basic_grid, bg='white')
        row1.pack(fill='x', pady=2)
        
        self.create_compact_field(row1, 'room_type', 'Room Type:', 
                                 ['living_room', 'bedroom', 'kitchen', 'bathroom', 'dining_room', 'office'], 
                                 side='left')
        
        self.create_compact_field(row1, 'room_size', 'Room Size:', 
                                 ['small', 'medium', 'large'], 
                                 side='right')
        
        # Row 2
        row2 = tk.Frame(basic_grid, bg='white')
        row2.pack(fill='x', pady=2)
        
        self.create_compact_field(row2, 'budget', 'Budget:', 
                                 ['low', 'medium', 'high'], 
                                 side='left')
        
        self.create_compact_field(row2, 'climate', 'Climate:', 
                                 ['hot', 'cold', 'temperate', 'humid'], 
                                 side='right')
        
        # Design Preferences Section
        design_frame = ttk.LabelFrame(
            parent, 
            text="🎨 Design Preferences",
            padding=10
        )
        design_frame.pack(fill='x', pady=(0, 10))
        
        # Create 2x2 grid for design preferences
        design_grid = tk.Frame(design_frame, bg='white')
        design_grid.pack(fill='x')
        
        # Row 1
        row1 = tk.Frame(design_grid, bg='white')
        row1.pack(fill='x', pady=2)
        
        self.create_compact_field(row1, 'style', 'Style:', 
                                 ['modern', 'traditional', 'minimalist', 'industrial', 'scandinavian', 'bohemian'], 
                                 side='left')
        
        self.create_compact_field(row1, 'color_pref', 'Color:', 
                                 ['warm', 'cool', 'neutral', 'bright'], 
                                 side='right')
        
        # Row 2
        row2 = tk.Frame(design_grid, bg='white')
        row2.pack(fill='x', pady=2)
        
        self.create_compact_field(row2, 'lighting', 'Lighting:', 
                                 ['natural', 'artificial', 'ambient', 'task'], 
                                 side='left')
        
        self.create_compact_field(row2, 'functionality', 'Function:', 
                                 ['relaxation', 'work', 'entertainment', 'dining', 'storage'], 
                                 side='right')
        
        # Personal Information Section
        personal_frame = ttk.LabelFrame(
            parent, 
            text="👥 Personal Information",
            padding=10
        )
        personal_frame.pack(fill='x', pady=(0, 10))
        
        # Create 1x2 grid for personal info
        personal_grid = tk.Frame(personal_frame, bg='white')
        personal_grid.pack(fill='x')
        
        row1 = tk.Frame(personal_grid, bg='white')
        row1.pack(fill='x', pady=2)
        
        self.create_compact_field(row1, 'family_size', 'Family Size:', 
                                 ['single', 'couple', 'small', 'large'], 
                                 side='left')
        
        self.create_compact_field(row1, 'lifestyle', 'Lifestyle:', 
                                 ['active', 'calm', 'social', 'private'], 
                                 side='right')
    
    def create_compact_field(self, parent, var_name, label_text, values, side='left'):
        """Create a compact labeled input field"""
        field_frame = tk.Frame(parent, bg='white')
        field_frame.pack(side=side, padx=5, pady=3, fill='x', expand=True)
        
        # Label
        label = tk.Label(
            field_frame, 
            text=label_text, 
            font=('Arial', 9, 'bold'),
            bg='white',
            fg='#2c3e50'
        )
        label.pack(anchor='w')
        
        # Combobox
        self.ui_vars[var_name] = tk.StringVar()
        combo = ttk.Combobox(
            field_frame, 
            textvariable=self.ui_vars[var_name],
            values=values, 
            state='readonly',
            font=('Arial', 9),
            width=18
        )
        combo.pack(fill='x')
        
        return combo
    
    def create_action_buttons(self, parent):
        """Create action buttons section"""
        button_frame = tk.Frame(parent, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=10)
        
        # Center the buttons
        center_frame = tk.Frame(button_frame, bg='#f0f0f0')
        center_frame.pack(anchor='center')
        
        # Get Recommendations Button
        get_rec_btn = tk.Button(
            center_frame,
            text="🔍 Get Recommendations",
            command=self.get_recommendations,
            bg='#3498db',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=8,
            relief='flat',
            cursor='hand2'
        )
        get_rec_btn.pack(side='left', padx=5)
        
        # Export PDF Button
        export_btn = tk.Button(
            center_frame,
            text="📄 Export PDF",
            command=self.export_to_pdf,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=8,
            relief='flat',
            cursor='hand2',
            state='disabled' if not PDF_AVAILABLE else 'normal'
        )
        export_btn.pack(side='left', padx=5)
        
        # Clear Button
        clear_btn = tk.Button(
            center_frame,
            text="🔄 Clear All",
            command=self.clear_form,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=8,
            relief='flat',
            cursor='hand2'
        )
        clear_btn.pack(side='left', padx=5)
        
        # Add hover effects
        self.add_button_hover_effect(get_rec_btn, '#2980b9', '#3498db')
        self.add_button_hover_effect(export_btn, '#c0392b', '#e74c3c')
        self.add_button_hover_effect(clear_btn, '#7f8c8d', '#95a5a6')
        
        # Store reference to export button
        self.export_btn = export_btn
    
    def add_button_hover_effect(self, button, hover_color, normal_color):
        """Add hover effect to buttons"""
        button.bind("<Enter>", lambda e: button.config(bg=hover_color))
        button.bind("<Leave>", lambda e: button.config(bg=normal_color))
    
    def create_results_section(self, parent):
        """Create results display section"""
        # Recommendations Section
        rec_frame = ttk.LabelFrame(
            parent, 
            text="📋 Recommendations",
            padding=10
        )
        rec_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        self.recommendations_text = scrolledtext.ScrolledText(
            rec_frame, 
            wrap='word',
            font=('Arial', 10),
            bg='#f8f9fa',
            fg='#2c3e50',
            relief='flat',
            borderwidth=1,
            state='disabled'  # Make read-only
        )
        self.recommendations_text.pack(fill='both', expand=True)
        
        # Explanations Section
        exp_frame = ttk.LabelFrame(
            parent, 
            text="💡 Explanations",
            padding=10
        )
        exp_frame.pack(fill='both', expand=True)
        
        self.explanation_text = scrolledtext.ScrolledText(
            exp_frame, 
            wrap='word',
            font=('Arial', 10),
            bg='#f8f9fa',
            fg='#2c3e50',
            relief='flat',
            borderwidth=1,
            state='disabled'  # Make read-only
        )
        self.explanation_text.pack(fill='both', expand=True)
    
    # ==================== UTILITY METHODS ====================
    
    def get_text(self, key):
        """Get localized text"""
        return self.expert_system.get_text(key)
    
    def change_language(self, event=None):
        """Handle language change"""
        self.current_language = self.ui_vars['language'].get()
        self.expert_system.set_language(self.current_language)
        self.update_ui_language()
    
    def update_ui_language(self):
        """Update UI language (placeholder for future implementation)"""
        # Additional language updates can be added here
    
    def clear_form(self):
        """Clear all form inputs and results"""
        # Clear all input variables
        for var_name in ['room_type', 'room_size', 'budget', 'style', 'color_pref', 
                        'lighting', 'functionality', 'family_size', 'lifestyle', 'climate']:
            if var_name in self.ui_vars:
                self.ui_vars[var_name].set('')
        
        # Clear result text areas (temporarily enable to clear)
        self.recommendations_text.config(state='normal')
        self.recommendations_text.delete('1.0', tk.END)
        self.recommendations_text.config(state='disabled')
        
        self.explanation_text.config(state='normal')
        self.explanation_text.delete('1.0', tk.END)
        self.explanation_text.config(state='disabled')
    
    def get_recommendations(self):
        """Get recommendations from expert system"""
        # Reset expert system
        self.expert_system.reset()
        self.expert_system.recommendations = []
        self.expert_system.explanations = []
        
        # Collect fact data from UI
        fact_data = {}
        field_mapping = {
            'room_type': 'room_type',
            'room_size': 'size',
            'budget': 'budget',
            'style': 'style',
            'color_pref': 'color_pref',
            'lighting': 'lighting',
            'functionality': 'functionality',
            'family_size': 'family_size',
            'lifestyle': 'lifestyle',
            'climate': 'climate'
        }
        
        for ui_field, fact_field in field_mapping.items():
            if ui_field in self.ui_vars and self.ui_vars[ui_field].get():
                fact_data[fact_field] = self.ui_vars[ui_field].get()
        
        # Validate input
        if not fact_data:
            messagebox.showwarning("Warning", "Please fill in at least one field.")
            return
        
        # Run expert system
        self.expert_system.declare(RoomInfo(**fact_data))
        self.expert_system.run()
        self.display_recommendations()
    
    def display_recommendations(self):
        """Display recommendations and explanations"""
        # Clear existing content (temporarily enable to modify)
        self.recommendations_text.config(state='normal')
        self.recommendations_text.delete('1.0', tk.END)
        
        self.explanation_text.config(state='normal')
        self.explanation_text.delete('1.0', tk.END)
        
        # Check if recommendations exist
        if not self.expert_system.recommendations:
            self.recommendations_text.insert(tk.END, "No specific recommendations found. Please try different parameters.")
            self.recommendations_text.config(state='disabled')
            self.explanation_text.config(state='disabled')
            return
        
        # Organize recommendations by category
        categories = {}
        for rec in self.expert_system.recommendations:
            category = rec['category']
            if category not in categories:
                categories[category] = []
            categories[category].append(rec)
        
        # Display recommendations
        rec_text = ""
        for category, items in categories.items():
            rec_text += f"\n{category.upper()}:\n"
            rec_text += "=" * (len(category) + 1) + "\n"
            for item in items:
                rec_text += f"• {item['item']}\n"
            rec_text += "\n"
        
        self.recommendations_text.insert(tk.END, rec_text)
        self.recommendations_text.config(state='disabled')
        
        # Display explanations
        exp_text = "EXPLANATIONS:\n"
        exp_text += "=" * 12 + "\n\n"
        for i, explanation in enumerate(self.expert_system.explanations, 1):
            exp_text += f"{i}. {explanation}\n\n"
        
        self.explanation_text.insert(tk.END, exp_text)
        self.explanation_text.config(state='disabled')
    
    def export_to_pdf(self):
        """Export recommendations to a beautifully formatted PDF"""
        if not PDF_AVAILABLE:
            messagebox.showerror("Error", "PDF export requires ReportLab library.\nInstall with: pip install reportlab")
            return
        
        # Check if there are recommendations to export
        if not self.expert_system.recommendations:
            messagebox.showwarning("Warning", "No recommendations to export. Please generate recommendations first.")
            return
        
        # Ask user for save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            title="Save Interior Design Recommendations"
        )
        
        if not filename:
            return
        
        try:
            self.create_pdf_report(filename)
            messagebox.showinfo("Success", f"PDF exported successfully to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export PDF:\n{str(e)}")
    
    def create_pdf_report(self, filename):
        """Create a professionally formatted PDF report"""
        # Create document
        doc = SimpleDocTemplate(filename, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
        styles = getSampleStyleSheet()
        story = []
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=HexColor('#2c3e50')
        )
        
        subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=styles['Heading2'],
            fontSize=16,
            spaceAfter=20,
            textColor=HexColor('#3498db')
        )
        
        category_style = ParagraphStyle(
            'CategoryStyle',
            parent=styles['Heading3'],
            fontSize=14,
            spaceAfter=10,
            textColor=HexColor('#e74c3c'),
            backgroundColor=HexColor('#f8f9fa'),
            borderPadding=5
        )
        
        body_style = ParagraphStyle(
            'BodyStyle',
            parent=styles['Normal'],
            fontSize=11,
            spaceAfter=8,
            alignment=TA_JUSTIFY
        )
        # Optional: Add logo
        logo_path = "assets/logo_.png"  # Ensure this path is correct and image exists
        if os.path.exists(logo_path):
            logo = RLImage(logo_path, width=100, height=100)  # Resize as needed
        logo.hAlign = 'CENTER'
        story.append(logo)
        story.append(Spacer(1, 0.1 * inch))
        # App Title and Tagline
        app_name_style = ParagraphStyle(
            'AppNameStyle',
            parent=styles['Heading1'],
            fontSize=36,
            alignment=TA_CENTER,
            textColor=HexColor('#2c3e50')
        )
        tagline_style = ParagraphStyle(
            'TaglineStyle',
            parent=styles['Normal'],
            fontSize=16,
            alignment=TA_CENTER,
            textColor=HexColor('#7f8c8d'),
            spaceAfter=20
        )
        app_title = Paragraph("NASQ", app_name_style)
        story.append(Spacer(1, 0.1 * inch))
        tagline = Paragraph("<i>Design smart. Live beautifully.</i>", tagline_style)
        story.append(app_title)
        story.append(Spacer(1, 0.3 * inch))
        story.append(tagline)
        story.append(Spacer(1, 0.2 * inch))
        # Title
        story.append(Paragraph("🏠 Interior Design Recommendations", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Date and time
        current_time = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        story.append(Paragraph(f"Generated on: {current_time}", styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # User Input Summary
        story.append(Paragraph("📋 Your Preferences", subtitle_style))
        
        # Create input summary table
        input_data = []
        field_labels = {
            'room_type': 'Room Type',
            'room_size': 'Room Size',
            'budget': 'Budget',
            'style': 'Style',
            'color_pref': 'Color Preference',
            'lighting': 'Lighting',
            'functionality': 'Functionality',
            'family_size': 'Family Size',
            'lifestyle': 'Lifestyle',
            'climate': 'Climate'
        }
        
        for field, label in field_labels.items():
            if field in self.ui_vars and self.ui_vars[field].get():
                value = self.ui_vars[field].get().replace('_', ' ').title()
                input_data.append([label, value])
        
        if input_data:
            input_table = Table(input_data, colWidths=[2*inch, 3*inch])
            input_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), HexColor('#f8f9fa')),
                ('TEXTCOLOR', (0, 0), (0, -1), HexColor('#2c3e50')),
                ('TEXTCOLOR', (1, 0), (1, -1), HexColor('#3498db')),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 1, HexColor('#e0e0e0')),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 8),
                ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            story.append(input_table)
        
        story.append(Spacer(1, 0.3*inch))
        
        # Recommendations
        story.append(Paragraph("🎯 Recommendations", subtitle_style))
        
        # Organize recommendations by category
        categories = {}
        for rec in self.expert_system.recommendations:
            category = rec['category']
            if category not in categories:
                categories[category] = []
            categories[category].append(rec)
        
        # Display each category
        for category, items in categories.items():
            # Category header
            story.append(Paragraph(f"📂 {category.upper()}", category_style))
            
            # Items in this category
            for item in items:
                story.append(Paragraph(f"• {item['item']}", body_style))
            
            story.append(Spacer(1, 0.15*inch))
        
        # Explanations
        if self.expert_system.explanations:
            story.append(Spacer(1, 0.2*inch))
            story.append(Paragraph("💡 Explanations", subtitle_style))
            
            for i, explanation in enumerate(self.expert_system.explanations, 1):
                story.append(Paragraph(f"{i}. {explanation}", body_style))
                story.append(Spacer(1, 0.1*inch))
        
        # Footer
        story.append(Spacer(1, 0.4*inch))
        footer_style = ParagraphStyle(
            'FooterStyle',
            parent=styles['Normal'],
            fontSize=9,
            alignment=TA_CENTER,
            textColor=HexColor('#7f8c8d')
        )
        story.append(Paragraph("Generated by Interior Design Expert System", footer_style))
        
        # Build PDF
        doc.build(story)
