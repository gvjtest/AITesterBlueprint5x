from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import os

out = r'D:\Development\AITesterBlueprint5X\Chapter_00_Skill_Basics\output\testcase.pdf'
styles = getSampleStyleSheet()
doc = SimpleDocTemplate(out, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
story = []
story.append(Paragraph('VWO Login Dashboard Test Cases', styles['Title']))
story.append(Spacer(1,12))

summary = [
    ['ID', 'Title', 'Priority', 'Type', 'Preconditions'],
    ['TC-01', 'Successful login with valid credentials', 'High', 'Functional', 'Valid user account exists and is active.'],
    ['TC-02', 'Login with invalid email format', 'High', 'Functional', 'Login page is loaded.'],
    ['TC-03', 'Login with valid email but wrong password', 'High', 'Functional', 'Valid user account exists.'],
    ['TC-04', 'Forgot password flow', 'High', 'Functional', 'User account exists; recovery email available.'],
    ['TC-05', 'Remember me persistence', 'Medium', 'Functional', 'Login page is accessible and user has not opted out.'],
    ['TC-06', 'Session timeout behavior', 'High', 'Security', 'User is logged in and idle session timeout is active.'],
    ['TC-07', 'Access denied for locked or disabled account', 'High', 'Security', 'Disabled or locked account exists.'],
    ['TC-08', 'SSO / enterprise login flow', 'High', 'Integration', 'SSO configuration is enabled for a test enterprise account.'],
    ['TC-09', 'Dashboard entry after successful authentication', 'High', 'Functional', 'User is authenticated.'],
    ['TC-10', 'Login on mobile device', 'Medium', 'Responsive', 'Mobile browser available and app supports responsive layout.'],
    ['TC-11', 'Keyboard and screen reader accessibility validation', 'High', 'Accessibility', 'Browser accessibility tooling is available.'],
    ['TC-12', 'HTTPS and security controls validation', 'High', 'Security', 'Application is loaded over HTTPS in QA/staging.'],
]

tbl = Table(summary, colWidths=[42, 190, 56, 80, 160])
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E5E7EB')),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]))
story.append(tbl)
story.append(Spacer(1,18))
story.append(Paragraph('Detailed Test Cases', styles['Heading2']))

cases = [
    ('TC-01', 'Objective: Validate that a user with valid credentials can successfully sign in and access the dashboard.', 'Preconditions: User exists in the system and has an active account. Login page is reachable via app.vwo.com.', 'Steps: 1. Open the login page. 2. Enter a valid email ID. 3. Enter the correct password. 4. Click Sign In.', 'Expected Result: User is authenticated successfully and redirected to the dashboard without an error message.'),
    ('TC-02', 'Objective: Verify the system validates malformed email addresses before attempting authentication.', 'Preconditions: Login page is visible.', 'Steps: 1. Enter an invalid email format such as abc or user@domain. 2. Enter any password. 3. Click Sign In.', 'Expected Result: The system displays a clear validation error and does not attempt login.'),
    ('TC-03', 'Objective: Verify wrong password handling for registered users.', 'Preconditions: Valid user account exists.', 'Steps: 1. Enter a valid email address. 2. Enter an incorrect password. 3. Click Sign In.', 'Expected Result: Authentication fails and user receives an appropriate error state without exposing account details.'),
    ('TC-04', 'Objective: Verify users can recover access through the forgot password flow.', 'Preconditions: User exists and can receive reset emails.', 'Steps: 1. Click Forgot Password. 2. Enter a valid email address. 3. Submit the form. 4. Check email inbox. 5. Use the reset link and set a new password.', 'Expected Result: Reset instructions are sent successfully, and the user can set a new password and log in using it.'),
    ('TC-05', 'Objective: Ensure the Remember Me / persistent session option behaves as expected.', 'Preconditions: Valid credentials are available and the browser allows session persistence.', 'Steps: 1. Log in with the Remember Me option enabled. 2. Close the browser. 3. Reopen the app and navigate to the login page or protected area.', 'Expected Result: User remains authenticated according to the configured session behavior, while invalid or timed sessions still require re-authentication.'),
    ('TC-06', 'Objective: Validate secure session handling when the session expires due to inactivity.', 'Preconditions: User is logged in and idle timeout is configured in the application.', 'Steps: 1. Log in as a valid user. 2. Remain idle beyond the configured timeout period. 3. Attempt to perform an action requiring active authentication.', 'Expected Result: Session expires securely and user is redirected to login with a clear message, without access to protected resources.'),
    ('TC-07', 'Objective: Verify the system blocks disabled or locked accounts appropriately.', 'Preconditions: Disabled or locked user account exists.', 'Steps: 1. Go to login page. 2. Enter credentials for the locked/disabled account. 3. Submit the form.', 'Expected Result: System denies access and displays the relevant error or lockout message.'),
    ('TC-08', 'Objective: Verify enterprise users can log in through supported SSO/OAuth configuration.', 'Preconditions: SSO test user exists and enterprise configuration is enabled.', 'Steps: 1. Navigate to the login page. 2. Select enterprise/SSO login. 3. Authenticate via the identity provider. 4. Return to the app dashboard.', 'Expected Result: The user is redirected back to the app and gains access only after successful identity provider authentication.'),
    ('TC-09', 'Objective: Verify successful login transitions to the correct dashboard experience.', 'Preconditions: Valid user account and functional application state available.', 'Steps: 1. Log in with valid credentials. 2. Observe the navigation and dashboard elements.', 'Expected Result: Authenticated user lands on the dashboard with expected widgets, menus, and permission-based content.'),
    ('TC-10', 'Objective: Validate responsive behavior of the login experience on mobile devices.', 'Preconditions: Mobile browser/device is available and app is responsive.', 'Steps: 1. Open the app on a mobile device/browser. 2. Enter valid credentials. 3. Review the layout and interactions on a smaller screen.', 'Expected Result: Fields, buttons, and error messages remain usable and readable on mobile without overlap or truncation.'),
    ('TC-11', 'Objective: Verify the login flow supports keyboard navigation and assistive technologies.', 'Preconditions: Accessibility tools or a screen reader is enabled.', 'Steps: 1. Navigate the login form using only the keyboard. 2. Confirm focus order and visible focus state. 3. Inspect labels, alt text, and screen-reader output.', 'Expected Result: All login controls are accessible, focus is visible, and screen reader output is meaningful and accurate.'),
    ('TC-12', 'Objective: Confirm the login experience enforces secure communication and basic security controls.', 'Preconditions: Application is configured in QA or Staging with HTTPS enabled.', 'Steps: 1. Open the login page using HTTPS. 2. Review browser security indicators and session behavior. 3. Validate that sensitive flows are protected and error messages do not leak unnecessary information.', 'Expected Result: The login flow is served securely over HTTPS, and no insecure or leaked details are exposed.')
]
for case_id, obj, pre, steps, expected in cases:
    story.append(Paragraph(f'{case_id}: {obj}', styles['Heading3']))
    story.append(Paragraph(pre, styles['BodyText']))
    story.append(Paragraph(steps, styles['BodyText']))
    story.append(Paragraph(expected, styles['BodyText']))
    story.append(Spacer(1,8))

story.append(Paragraph('Acceptance Summary: All critical login, forgot-password, security, and session flows are covered. Accessibility, responsiveness, and enterprise login scenarios are included.', styles['BodyText']))

doc.build(story)
print('Created PDF at:', out)
print('Exists:', os.path.exists(out))
print('Size:', os.path.getsize(out) if os.path.exists(out) else 0)
