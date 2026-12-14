import os
import shutil
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#6B7280"))
        
        # Header (pages after page 1)
        if self._pageNumber > 1:
            self.drawString(36, 806, "VWO.com — Test Plan: SUP-1 (SOAP Request No-Headers Error)")
            self.drawRightString(559, 806, "DRAFT — PENDING REVIEW")
            self.setStrokeColor(colors.HexColor("#E5E7EB"))
            self.setLineWidth(0.5)
            self.line(36, 800, 559, 800)

        # Footer
        self.setStrokeColor(colors.HexColor("#E5E7EB"))
        self.setLineWidth(0.5)
        self.line(36, 36, 559, 36)
        self.drawString(36, 25, "Confidential — Internal Quality Assurance Document | VWO.com (Blingify)")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(559, 25, page_text)
        self.restoreState()


def build_pdf(output_paths):
    doc = SimpleDocTemplate(
        output_paths[0],
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=46,
        bottomMargin=46
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#1E3A8A')
    )

    h1_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#1E3A8A'),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SubSectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#1F2937'),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#374151')
    )

    body_bold = ParagraphStyle(
        'CustomBodyBold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    tbl_header = ParagraphStyle(
        'TblHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor('#1E3A8A')
    )

    tbl_cell = ParagraphStyle(
        'TblCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor('#1F2937')
    )

    tbl_cell_bold = ParagraphStyle(
        'TblCellBold',
        parent=tbl_cell,
        fontName='Helvetica-Bold'
    )

    gate_title = ParagraphStyle(
        'GateTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#991B1B')
    )

    gate_body = ParagraphStyle(
        'GateBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#7F1D1D')
    )

    banner_badge = ParagraphStyle(
        'BannerBadge',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#B45309'),
        alignment=1
    )

    story = []

    # ---------------------------------------------------------
    # HEADER / BRANDING BLOCK
    # ---------------------------------------------------------
    logo_path = r'D:\Development\AITesterBlueprint5X\WORKAREA\Chapter_01_Skill_Advanced\advanced-testplan-creator-skill\misc\company-logo.jpg'
    logo_img = Image(logo_path, width=48, height=48)

    company_info_text = (
        "<b>VWO.com (A Blingify Product)</b><br/>"
        "<font size=7.5 color='#4B5563'>Global Leader in A/B Testing, Web Experimentation & Analytics | 5,000+ Employees<br/>"
        "Quality Assurance & Test Engineering Center of Excellence | STLC Phase: Test Planning</font>"
    )
    company_para = Paragraph(company_info_text, body_style)

    header_table = Table(
        [[logo_img, company_para]],
        colWidths=[56, 467]
    )
    header_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1E3A8A'), spaceBefore=2, spaceAfter=8))

    # Document Title
    story.append(Paragraph("TEST PLAN — SUP-1", title_style))
    story.append(Paragraph("<b>Title:</b> Verify that with no headers, in the soap request, error should come to user with 200 OK message", h2_style))
    story.append(Spacer(1, 4))

    # Draft Notice Callout
    draft_banner = Table(
        [[Paragraph("⚠️ <b>STATUS: DRAFT — PENDING HUMAN REVIEW</b><br/>"
                    "<font size=7.5>This test plan was generated via Advanced Test Plan Creator Skill. "
                    "It is NOT approved until a QA owner/tester signs off on the Human Review Gate (Section 8).</font>", banner_badge)]],
        colWidths=[523]
    )
    draft_banner.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FEF3C7')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#F59E0B')),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ]))
    story.append(draft_banner)
    story.append(Spacer(1, 8))

    # Ticket Metadata Table
    meta_data = [
        [Paragraph("Jira Issue Key", tbl_header), Paragraph("SUP-1", tbl_cell_bold),
         Paragraph("Issue Type", tbl_header), Paragraph("[System] Incident", tbl_cell)],
        [Paragraph("Project", tbl_header), Paragraph("Support (SUP)", tbl_cell),
         Paragraph("Priority / Severity", tbl_header), Paragraph("Medium", tbl_cell)],
        [Paragraph("Status", tbl_header), Paragraph("Open (To Do)", tbl_cell),
         Paragraph("Reporter / Author", tbl_header), Paragraph("Vijay Gururaja", tbl_cell)],
        [Paragraph("Target Component", tbl_header), Paragraph("SOAP Web Services / Gateway", tbl_cell),
         Paragraph("Attachments", tbl_header), Paragraph("image-20261029-095606.png (Captured)", tbl_cell)],
    ]
    meta_table = Table(meta_data, colWidths=[95, 166, 95, 167])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F3F4F6')),
        ('BACKGROUND', (2, 0), (2, -1), colors.HexColor('#F3F4F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D1D5DB')),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))

    # ---------------------------------------------------------
    # 1. SCOPE AND OBJECTIVES
    # ---------------------------------------------------------
    story.append(Paragraph("1. Scope and Objective", h1_style))
    p_scope = (
        "<b>Context:</b> Ticket SUP-1 reports an incident/requirement regarding SOAP request processing. "
        "When an incoming SOAP request contains no headers, the service must return a graceful error response with HTTP 200 OK status code.<br/>"
        "<b>In Scope:</b><br/>"
        "• Verification of SOAP request payloads arriving without HTTP headers (e.g., missing SOAPAction, Content-Type).<br/>"
        "• Verification of SOAP XML Envelopes with missing or empty SOAP Header elements (&lt;soap:Header&gt;).<br/>"
        "• Verification that the HTTP response code is strictly 200 OK as specified.<br/>"
        "• Validation of error payload structure (SOAP Fault vs. custom error XML/JSON) and user-facing clarity.<br/>"
        "• Security inspection to ensure missing-header fault responses do not leak internal stack traces or server paths.<br/>"
        "• Baseline verification that valid SOAP requests with complete headers continue to succeed (Regression protection).<br/>"
        "<b>Out of Scope:</b><br/>"
        "• Unrelated REST API endpoints or UI-based workflows.<br/>"
        "• Long-duration stress or distributed load testing beyond single-node concurrency checks.<br/>"
        "<b>Testing Objective:</b> Prove that the SOAP service handles missing headers predictably and safely, returning HTTP 200 OK with an informative error payload, without crashing the application container or exposing sensitive architectural details."
    )
    story.append(Paragraph(p_scope, body_style))
    story.append(Spacer(1, 8))

    # ---------------------------------------------------------
    # 2. REQUIREMENT GAP-ANALYSIS CHECKLIST
    # ---------------------------------------------------------
    story.append(Paragraph("2. Requirement Gap-Analysis Checklist (references/requirement-checklist.md)", h1_style))
    story.append(Paragraph(
        "Evaluation score: <b>✅ Present</b> · <b>⚠️ Ambiguous</b> · <b>❌ Missing</b>. "
        "All ambiguous and missing items are converted into explicit questions for the author.",
        body_style
    ))
    story.append(Spacer(1, 4))

    chk_data = [
        [Paragraph("Category", tbl_header), Paragraph("Checklist Item", tbl_header), Paragraph("Score", tbl_header), Paragraph("Tester Observation & Findings", tbl_header)],
        [Paragraph("Functional", tbl_cell_bold), Paragraph("Clear user story / goal", tbl_cell), Paragraph("❌ Missing", tbl_cell_bold), Paragraph("No 'As a / I want / So that' narrative. Only a single summary line exists.", tbl_cell)],
        [Paragraph("Functional", tbl_cell_bold), Paragraph("Testable acceptance criteria", tbl_cell), Paragraph("❌ Missing", tbl_cell_bold), Paragraph("Zero formal Acceptance Criteria provided in the Jira ticket.", tbl_cell)],
        [Paragraph("Functional", tbl_cell_bold), Paragraph("Happy path fully described", tbl_cell), Paragraph("⚠️ Ambiguous", tbl_cell_bold), Paragraph("Normal valid request with complete headers is unstated.", tbl_cell)],
        [Paragraph("Functional", tbl_cell_bold), Paragraph("Negative / error paths described", tbl_cell), Paragraph("⚠️ Ambiguous", tbl_cell_bold), Paragraph("States error should come with 200 OK, but error schema/code is not defined.", tbl_cell)],
        [Paragraph("Functional", tbl_cell_bold), Paragraph("Boundary & empty states", tbl_cell), Paragraph("❌ Missing", tbl_cell_bold), Paragraph("Missing distinction between HTTP headers vs SOAP XML Envelope headers.", tbl_cell)],
        [Paragraph("Data/Env", tbl_cell_bold), Paragraph("Required test data / payload specified", tbl_cell), Paragraph("❌ Missing", tbl_cell_bold), Paragraph("No sample SOAP request XML, WSDL, or endpoint URL provided.", tbl_cell)],
        [Paragraph("Data/Env", tbl_cell_bold), Paragraph("Target environment named", tbl_cell), Paragraph("❌ Missing", tbl_cell_bold), Paragraph("Not specified which environment (Dev, QA, Staging) hosts the service.", tbl_cell)],
        [Paragraph("Non-Functional", tbl_cell_bold), Paragraph("Security / Information disclosure", tbl_cell), Paragraph("⚠️ Ambiguous", tbl_cell_bold), Paragraph("Risk of unhandled NullPointerException exposing Java/server stack traces.", tbl_cell)],
        [Paragraph("Cross-Cutting", tbl_cell_bold), Paragraph("Regression / Gateway impact", tbl_cell), Paragraph("⚠️ Ambiguous", tbl_cell_bold), Paragraph("Returning 200 OK for errors violates standard SOAP 1.1/1.2; client impact unstated.", tbl_cell)],
        [Paragraph("Clarity", tbl_cell_bold), Paragraph("Unambiguous terminology", tbl_cell), Paragraph("⚠️ Ambiguous", tbl_cell_bold), Paragraph("'no headers' & 'user' ambiguous; typo 'messagea' in attachment.", tbl_cell)],
    ]

    chk_table = Table(chk_data, colWidths=[65, 130, 60, 268])
    chk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F3F4F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D1D5DB')),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(chk_table)
    story.append(Spacer(1, 8))

    # ---------------------------------------------------------
    # 3. GAPS AND QUESTIONS FOR THE OWNER
    # ---------------------------------------------------------
    story.append(Paragraph("3. Gaps and Questions for the Ticket Owner (Author: Vijay Gururaja)", h1_style))
    story.append(Paragraph(
        "<i>\"A tester's greatest leverage is asking the decisive question before the bug ships.\"</i><br/>"
        "The following questions must be answered by the author or product team to unblock execution:",
        body_style
    ))
    story.append(Spacer(1, 4))

    q_data = [
        [Paragraph("#", tbl_header), Paragraph("Area", tbl_header), Paragraph("Finding (⚠️/❌)", tbl_header), Paragraph("Question to Author (Vijay Gururaja)", tbl_header)],
        [
            Paragraph("Q1", tbl_cell_bold),
            Paragraph("Header Definition", tbl_cell_bold),
            Paragraph("❌ Ambiguous Scope", tbl_cell),
            Paragraph("Does <b>'no headers'</b> mean:<br/>"
                      "a) Missing HTTP request headers (e.g., missing <code>SOAPAction</code> or <code>Content-Type: text/xml</code>)?<br/>"
                      "b) Missing SOAP Envelope Header element (omitted <code>&lt;soap:Header&gt;</code> or empty <code>&lt;soap:Header/&gt;</code>)?<br/>"
                      "c) Missing WS-Security authentication headers (e.g., <code>&lt;wsse:Security&gt;</code>)?", tbl_cell)
        ],
        [
            Paragraph("Q2", tbl_cell_bold),
            Paragraph("Error Payload Schema", tbl_cell_bold),
            Paragraph("❌ Missing Spec", tbl_cell),
            Paragraph("What is the exact response schema expected when headers are omitted?<br/>"
                      "• Is it a standard <code>&lt;soap:Fault&gt;</code> with <code>faultcode</code> and <code>faultstring</code>?<br/>"
                      "• Or a custom application XML tag (e.g. <code>&lt;ErrorResponse&gt;</code>)?<br/>"
                      "• What exact error code and human-readable error message string must be returned?", tbl_cell)
        ],
        [
            Paragraph("Q3", tbl_cell_bold),
            Paragraph("HTTP 200 vs 4xx/500", tbl_cell_bold),
            Paragraph("⚠️ Standard Violation", tbl_cell),
            Paragraph("SOAP 1.1 / 1.2 standards specify HTTP 500 for SOAP Faults, and HTTP 400 for malformed client requests. "
                      "Is returning <b>HTTP 200 OK</b> mandatory for legacy ESB/client compatibility? "
                      "Will downstream consumers parse HTTP 200 responses as success if they rely on HTTP status codes?", tbl_cell)
        ],
        [
            Paragraph("Q4", tbl_cell_bold),
            Paragraph("Target Endpoint & Operation", tbl_cell_bold),
            Paragraph("❌ Missing Spec", tbl_cell),
            Paragraph("What is the exact Service Name, WSDL URL, endpoint path, and operation/action under test? "
                      "Which testing environment (QA, Staging) has this fix deployed?", tbl_cell)
        ],
        [
            Paragraph("Q5", tbl_cell_bold),
            Paragraph("Security & Logging", tbl_cell_bold),
            Paragraph("⚠️ Security Risk", tbl_cell),
            Paragraph("Must we verify that no Java runtime exceptions or server stack traces are leaked inside the 200 OK response payload? "
                      "Should missing headers trigger a warning log with a correlation/tracking ID in the server logs?", tbl_cell)
        ],
    ]

    q_table = Table(q_data, colWidths=[24, 75, 75, 349])
    q_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F3F4F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D1D5DB')),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(q_table)
    story.append(Spacer(1, 10))

    # ---------------------------------------------------------
    # 4. TEST SCENARIOS (P0 / P1 / P2)
    # ---------------------------------------------------------
    story.append(Paragraph("4. Test Scenarios (P0 / P1 / P2 Traceability Matrix)", h1_style))
    story.append(Paragraph(
        "Derived from ticket summary, edge-case analysis, and security best practices. "
        "Each scenario maps directly to the acceptance criteria or a surfaced gap.",
        body_style
    ))
    story.append(Spacer(1, 4))

    scenarios_data = [
        [Paragraph("ID", tbl_header), Paragraph("Pri", tbl_header), Paragraph("Type", tbl_header), Paragraph("Test Scenario & Steps", tbl_header), Paragraph("Expected Result", tbl_header), Paragraph("Traceability", tbl_header)],
        [
            Paragraph("TS-01", tbl_cell_bold), Paragraph("P0", tbl_cell_bold), Paragraph("Negative", tbl_cell),
            Paragraph("<b>Omit SOAP Envelope Header element</b><br/>Send SOAP request containing only &lt;soap:Body&gt; with no &lt;soap:Header&gt; tag.", tbl_cell),
            Paragraph("HTTP 200 OK returned; response body contains well-formed error XML clearly explaining missing header; server does not crash.", tbl_cell),
            Paragraph("Ticket SUP-1 Core requirement", tbl_cell)
        ],
        [
            Paragraph("TS-02", tbl_cell_bold), Paragraph("P0", tbl_cell_bold), Paragraph("Negative", tbl_cell),
            Paragraph("<b>Empty SOAP Header tag</b><br/>Send SOAP request with self-closing &lt;soap:Header/&gt; or empty tags &lt;soap:Header&gt;&lt;/soap:Header&gt;.", tbl_cell),
            Paragraph("HTTP 200 OK returned; response contains proper error message indicating required header elements are missing.", tbl_cell),
            Paragraph("Gap Q1 / Boundary", tbl_cell)
        ],
        [
            Paragraph("TS-03", tbl_cell_bold), Paragraph("P0", tbl_cell_bold), Paragraph("Negative", tbl_cell),
            Paragraph("<b>Missing HTTP SOAPAction Header</b><br/>Send HTTP POST request omitting the HTTP header 'SOAPAction' entirely.", tbl_cell),
            Paragraph("Verify service behavior: returns HTTP 200 OK with error payload (or validates HTTP-level handling without unhandled 500 error).", tbl_cell),
            Paragraph("Gap Q1 / HTTP Headers", tbl_cell)
        ],
        [
            Paragraph("TS-04", tbl_cell_bold), Paragraph("P0", tbl_cell_bold), Paragraph("Negative", tbl_cell),
            Paragraph("<b>Missing or Invalid Content-Type</b><br/>Send SOAP POST request omitting 'Content-Type' header or sending text/plain.", tbl_cell),
            Paragraph("Verify graceful error handling with 200 OK (or configured gateway protocol error) without raw container fault.", tbl_cell),
            Paragraph("Gap Q1 / HTTP Headers", tbl_cell)
        ],
        [
            Paragraph("TS-05", tbl_cell_bold), Paragraph("P0", tbl_cell_bold), Paragraph("Positive", tbl_cell),
            Paragraph("<b>Regression Baseline: Valid Request with All Headers</b><br/>Send standard SOAP request with complete HTTP and XML headers.", tbl_cell),
            Paragraph("HTTP 200 OK returned with valid business payload; confirms fix for missing headers did not break valid traffic.", tbl_cell),
            Paragraph("Regression Protection", tbl_cell)
        ],
        [
            Paragraph("TS-06", tbl_cell_bold), Paragraph("P1", tbl_cell_bold), Paragraph("Boundary", tbl_cell),
            Paragraph("<b>Partial / Malformed Header elements</b><br/>Send SOAP Header with missing required sub-elements (e.g. auth token or transaction ID).", tbl_cell),
            Paragraph("HTTP 200 OK returned; specific validation message stating which sub-element was missing.", tbl_cell),
            Paragraph("Gap Q1 / Q2", tbl_cell)
        ],
        [
            Paragraph("TS-07", tbl_cell_bold), Paragraph("P1", tbl_cell_bold), Paragraph("Security", tbl_cell),
            Paragraph("<b>Security & Information Leakage Audit</b><br/>Inspect response body when headers are omitted.", tbl_cell),
            Paragraph("Zero stack traces, zero internal IP addresses, zero framework/library versions exposed in response body.", tbl_cell),
            Paragraph("Gap Q5 / Security Guardrail", tbl_cell)
        ],
        [
            Paragraph("TS-08", tbl_cell_bold), Paragraph("P1", tbl_cell_bold), Paragraph("Validation", tbl_cell),
            Paragraph("<b>XML Well-formedness & Schema Compliance</b><br/>Validate response XML against SOAP WSDL/XSD schema.", tbl_cell),
            Paragraph("Response XML is strictly well-formed, parsable by standard XML parsers without parsing syntax errors.", tbl_cell),
            Paragraph("Gap Q2 / Interoperability", tbl_cell)
        ],
        [
            Paragraph("TS-09", tbl_cell_bold), Paragraph("P2", tbl_cell_bold), Paragraph("Load", tbl_cell),
            Paragraph("<b>Concurrent Missing-Header Requests</b><br/>Send 50 concurrent requests with missing headers to test thread safety.", tbl_cell),
            Paragraph("All 50 requests return HTTP 200 OK error response consistently; no deadlocks or socket leaks.", tbl_cell),
            Paragraph("Non-functional / Stability", tbl_cell)
        ],
        [
            Paragraph("TS-10", tbl_cell_bold), Paragraph("P2", tbl_cell_bold), Paragraph("Observability", tbl_cell),
            Paragraph("<b>Server Logging & Audit Verification</b><br/>Check server/gateway logs upon receiving headerless request.", tbl_cell),
            Paragraph("Log entry generated at WARN/INFO level with unique Request ID; no sensitive credentials logged.", tbl_cell),
            Paragraph("Gap Q5 / Observability", tbl_cell)
        ],
    ]

    scenarios_table = Table(scenarios_data, colWidths=[30, 22, 45, 160, 186, 80])
    scenarios_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F3F4F6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D1D5DB')),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 3.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3.5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(scenarios_table)
    story.append(Spacer(1, 10))

    # ---------------------------------------------------------
    # 5. TEST DATA AND ENVIRONMENT
    # ---------------------------------------------------------
    story.append(Paragraph("5. Test Data and Environment", h1_style))
    p_data_env = (
        "<b>Test Artifacts & Payloads:</b><br/>"
        "• <i>Payload A (Valid Baseline):</i> Full SOAP Envelope containing valid &lt;soap:Header&gt; and authentic credentials.<br/>"
        "• <i>Payload B (No Header Element):</i> SOAP Envelope containing only &lt;soap:Body&gt; with valid operation payload.<br/>"
        "• <i>Payload C (Empty Header Element):</i> SOAP Envelope containing &lt;soap:Header/&gt;.<br/>"
        "• <i>Payload D (Malformed/Partial Header):</i> SOAP Header with missing required sub-tags.<br/>"
        "<b>Test Execution Tools:</b> Postman, SoapUI, curl, and Python automated test scripts.<br/>"
        "<b>Environment Configuration:</b> Dedicated QA / Staging SOAP service instance with application server logging enabled."
    )
    story.append(Paragraph(p_data_env, body_style))
    story.append(Spacer(1, 8))

    # ---------------------------------------------------------
    # 6. RISKS AND ASSUMPTIONS
    # ---------------------------------------------------------
    story.append(Paragraph("6. Risks and Assumptions", h1_style))
    p_risks = (
        "<b>Assumptions Made:</b><br/>"
        "1. Assumed the service protocol is SOAP 1.1 or SOAP 1.2 over HTTP POST.<br/>"
        "2. Assumed the requirement for HTTP 200 OK with an error payload is an intentional architectural decision (e.g. legacy enterprise ESB requirement).<br/>"
        "3. Assumed a representative test endpoint and sample WSDL will be provided by the development team.<br/>"
        "<b>Risks Identified:</b><br/>"
        "• <i>Client Integration Failure:</i> Modern API gateways and client SDKs often treat HTTP 200 as successful execution and may fail while attempting to deserialize the business response.<br/>"
        "• <i>Security Masking:</i> Masking errors under HTTP 200 OK might evade certain Web Application Firewall (WAF) or API monitoring anomaly rules unless content inspection is enabled.<br/>"
        "• <i>Unhandled NullPointer:</i> Code inspecting headers without null-checks could crash backend worker threads."
    )
    story.append(Paragraph(p_risks, body_style))
    story.append(Spacer(1, 8))

    # ---------------------------------------------------------
    # 7. ENTRY AND EXIT CRITERIA
    # ---------------------------------------------------------
    story.append(Paragraph("7. Entry and Exit Criteria", h1_style))
    p_criteria = (
        "<b>Entry Criteria:</b><br/>"
        "1. The ticket author (Vijay Gururaja) clarifies and signs off on the open questions in Section 3.<br/>"
        "2. Target QA/Staging SOAP service deployed with the latest code build.<br/>"
        "3. WSDL contract and sample request schemas provided to QA.<br/>"
        "<b>Exit Criteria:</b><br/>"
        "1. 100% of P0 test scenarios (TS-01 through TS-05) executed and passing.<br/>"
        "2. Zero security vulnerabilities or raw stack traces exposed in responses (TS-07 passed).<br/>"
        "3. No regression observed on standard valid requests with complete headers.<br/>"
        "4. Human QA Sign-off recorded on the final Test Plan and execution summary."
    )
    story.append(Paragraph(p_criteria, body_style))
    story.append(Spacer(1, 10))

    # ---------------------------------------------------------
    # 8. HUMAN REVIEW GATE (MANDATORY)
    # ---------------------------------------------------------
    gate_content = [
        Paragraph("🛑 8. HUMAN REVIEW GATE (MANDATORY APPROVAL)", gate_title),
        Spacer(1, 4),
        Paragraph(
            "<b>Important:</b> In accordance with the <i>Advanced Test Plan Creator Skill</i> workflow rules, "
            "this document is a <b>DRAFT</b>. The AI assistant must STOP here and NOT proceed to test case "
            "implementation or test automation until the human QA owner approves or edits the plan.<br/><br/>"
            "<b>Summary of What Was Assumed:</b><br/>"
            "• Assumed 'no headers' includes both missing SOAP XML headers and missing HTTP request headers.<br/>"
            "• Assumed the requirement for HTTP 200 OK is mandatory despite being non-standard for SOAP faults.<br/>"
            "• Assumed target service is SOAP 1.1/1.2 running in QA environment.<br/><br/>"
            "<b>Summary of What Could NOT Be Confirmed:</b><br/>"
            "• The exact error response XML schema/format (SOAP Fault vs Custom XML).<br/>"
            "• The exact service endpoint, WSDL location, and operation name.<br/>"
            "• The reason for requiring HTTP 200 OK instead of standard HTTP 500/400.<br/><br/>"
            "<b>Open Questions Blocking Final Sign-off:</b><br/>"
            "• Refer to Section 3: Questions Q1, Q2, Q3, and Q4 require answers from Vijay Gururaja.<br/><br/>"
            "▶ <b>ACTION REQUIRED:</b> Please review the drafted test scenarios, assumptions, and open questions. "
            "<b>Approve, or edit, before I continue to writing test cases or test automation.</b>",
            gate_body
        )
    ]

    gate_table = Table([[gate_content]], colWidths=[523])
    gate_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FEE2E2')),
        ('BOX', (0, 0), (-1, -1), 1.5, colors.HexColor('#DC2626')),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    
    story.append(KeepTogether(gate_table))

    # Build the document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated PDF: {output_paths[0]}")

    # Copy to all target output paths
    for p in output_paths[1:]:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copyfile(output_paths[0], p)
        print(f"Copied to: {p}")

if __name__ == '__main__':
    filename = "TestPlan - SUP-1 Verify that with no headers, in the soap request, error should come to user with 200 OK message.pdf"
    # Clean filename for filesystem compatibility
    safe_filename = "TestPlan - SUP-1 - Verify that with no headers in the soap request error should come to user with 200 OK message.pdf"

    path1 = os.path.join(r"D:\Development\AITesterBlueprint5X\WORKAREA\Chapter_01_Skill_Advanced\output", safe_filename)
    path2 = os.path.join(r"D:\Development\AITesterBlueprint5X\WORKAREA\Chapter_01_Skill_Advanced\advanced-testplan-creator-skill\output", safe_filename)

    os.makedirs(os.path.dirname(path1), exist_ok=True)
    os.makedirs(os.path.dirname(path2), exist_ok=True)

    build_pdf([path1, path2])

