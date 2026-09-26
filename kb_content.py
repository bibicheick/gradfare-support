# GradFare Support Center — knowledge base content.
# Edit here, then run:  python build_kb.py   (rewrites the KB section and search index in index.html)
# Every article must match how app.gradfare.com actually works today.

A = "https://app.gradfare.com"

CATEGORIES = [
    ("getting-started", "Getting Started", "bolt"),
    ("sis", "PeopleSoft & SIS", "link"),
    ("student-portal", "Student Portal", "user"),
    ("tickets", "Guest Tickets & Wallet", "ticket"),
    ("seating", "Seating", "grid"),
    ("checkin", "Ceremony-Day Check-in", "scan"),
    ("live-stage", "Live Stage Display", "screen"),
    ("admin", "Admin & Reports", "gear"),
    ("security", "Security & Data", "shield"),
]

ARTICLES = [
# ── GETTING STARTED ──────────────────────────────────────────────────────────
("getting-started", "set-up-ceremony", "How do I set up my first ceremony?",
 "event create new event tickets per student venue capacity date",
 f"""<p>Most colleges are ready in about 15 minutes.</p>
<ol>
<li>Sign in at <a href="{A}" target="_blank">app.gradfare.com</a> with your admin account.</li>
<li>Go to <strong>Events → + New Event</strong>.</li>
<li>Enter the <strong>Event Name</strong>, <strong>Venue</strong>, <strong>Capacity</strong>, <strong>Tickets per Student</strong> (1–20 guest tickets per graduate) and the <strong>Date &amp; Time</strong>, then click <strong>Create Event</strong>.</li>
<li>Add your graduates — see <em>How do I import my graduates?</em></li>
<li>Send each graduate their portal link — see <em>How do graduates get their portal link?</em></li>
</ol>
<p>Click the event in the <strong>Events</strong> list at any time to open its detail page: overview, students, tickets, check-in, reader cards and the Live Stage links. The <strong>Event ID</strong> badge at the top is the number your SIS team uses for PeopleSoft sync.</p>"""),

("getting-started", "import-graduates", "How do I import my graduates from a spreadsheet?",
 "import csv excel xlsx roster students upload google sheets paste columns emplid",
 """<p>Go to <strong>Data Import</strong>. You can bring graduates in three ways:</p>
<ul>
<li><strong>CSV / Excel</strong> — upload a <code>.csv</code> or <code>.xlsx</code> file.</li>
<li><strong>Smart Paste</strong> — copy rows straight from Excel or Google Sheets and paste them.</li>
<li><strong>Google Sheets</strong> — paste the link to a sheet shared as "Anyone with the link can view".</li>
</ul>
<p>Each row needs a <strong>first name, last name, email</strong> and <strong>student ID</strong>. GradFare recognises common column names automatically — for example <code>EMPLID</code>, <code>Student ID</code>, <code>Banner ID</code>, <code>First Name</code>, <code>Email Address</code>, or a single <code>Full Name</code> column.</p>
<ol>
<li>Choose the ceremony, then upload or paste your data.</li>
<li>Check the preview. Rows with problems are listed with the reason.</li>
<li>Click <strong>Import</strong>. Graduates already in GradFare (same email or student ID) are skipped, never duplicated.</li>
</ol>
<p>Importing does not message anyone. When you're ready, send portal links from <strong>Notifications</strong>.</p>
<p>Connected to PeopleSoft? Use the SIS integration instead so eligibility stays in sync — see the <em>PeopleSoft &amp; SIS</em> section.</p>"""),

("getting-started", "send-portal-links", "How do graduates get their portal link?",
 "portal link send invite email text sms resend copy",
 """<p>Every graduate has a personal portal link. Nothing is sent automatically when you import, so you control the timing.</p>
<ul>
<li><strong>Everyone at once:</strong> go to <strong>Notifications</strong>, choose <strong>✉ Email</strong> (or <strong>💬 SMS</strong>), pick the ceremony and the <strong>Portal Link</strong> template, review the message and click <strong>Send</strong>.</li>
<li><strong>One graduate:</strong> on the <strong>Students</strong> page, click <strong>✉ Send</strong> next to their name to email the link, or <strong>📋 Copy</strong> to paste it into your own email or chat.</li>
</ul>
<p>Text messages can only go to graduates with a mobile number on file (numbers come from your SIS sync).</p>"""),

("getting-started", "staff-accounts", "How do I add staff accounts?",
 "staff user add invite role admin permissions password team",
 """<p>Admins go to <strong>Staff → + Add User</strong> and enter the person's name, email and role:</p>
<ul>
<li><strong>Admin</strong> — everything, including settings, approvals, notifications, imports and staff.</li>
<li><strong>Staff</strong> — day-to-day work: events, students, tickets, seating, program and ceremony-day check-in.</li>
</ul>
<p>GradFare emails the new user a temporary password. Ask them to sign in and choose their own password with <strong>Forgot password?</strong> on the sign-in page. <strong>🔒 Reset Password</strong> on the Staff page sends a fresh temporary password at any time.</p>"""),

("getting-started", "sign-in-help", "I can't sign in or I forgot my password",
 "login password reset forgot locked sign in session logout",
 """<ol>
<li>On the sign-in page, click <strong>Forgot password?</strong> and enter your work email.</li>
<li>Open the email from GradFare and follow the link within <strong>1 hour</strong>.</li>
<li>Choose a new password (at least 8 characters). For your security, this signs you out on every other device.</li>
</ol>
<p>After several wrong passwords, sign-in pauses for a few minutes — wait, then try again. GradFare also signs you out after 30 minutes without activity; just sign back in.</p>
<p>No reset email? Check spam, confirm you used the address your admin registered, or ask an admin to use <strong>🔒 Reset Password</strong> on the Staff page.</p>"""),

("getting-started", "browsers-devices", "Which browsers and devices are supported?",
 "browser chrome safari edge firefox iphone android ipad device requirements",
 """<ul>
<li><strong>Admin dashboard:</strong> current Chrome, Edge, Safari or Firefox on a laptop or desktop.</li>
<li><strong>Student portal and guest tickets:</strong> any modern phone browser — Safari on iPhone, Chrome on Android. Nothing to install.</li>
<li><strong>Check-in and stage scanning:</strong> any phone, tablet or laptop with a camera. External USB cameras work and can be chosen from the camera menu.</li>
<li><strong>Venue Display:</strong> Chrome on a laptop or mini-PC connected to the venue screen by HDMI.</li>
<li><strong>Wallet passes:</strong> Apple Wallet on iPhone; Google Wallet on Android.</li>
</ul>
<p>Internet Explorer is not supported.</p>"""),

# ── PEOPLESOFT & SIS ─────────────────────────────────────────────────────────
("sis", "sis-how", "How does the PeopleSoft integration work?",
 "peoplesoft sis banner integration sync api webhook eligibility degree checkout",
 """<p>Your SIS <strong>sends</strong> graduate records to GradFare over a secure HTTPS API — GradFare never needs access to your PeopleSoft system.</p>
<ul>
<li><strong>Graduate roster:</strong> new graduates are created and existing ones updated (name, email, phone, degree, department, honors, ticket allowance).</li>
<li><strong>Eligibility:</strong> degree-checkout status (for example PeopleSoft <code>DEGR_CHKOUT_STAT</code> values <code>AW</code>, <code>EG</code>, <code>AG</code>, <code>AP</code>, <code>PN</code>) marks who is eligible. Ineligible graduates are skipped by bulk notifications.</li>
<li><strong>CSV drop:</strong> if a scheduled file export is easier than an API call, the SIS can upload a CSV instead.</li>
</ul>
<p>PeopleSoft and Banner field names (such as <code>EMPLID</code>, <code>FIRST_NAME</code>, <code>EMAIL_ADDR</code>) are recognised as they are, so no data mapping is needed in most cases. Send the SIS integration guide request to <a href="mailto:support@gradfare.com">support@gradfare.com</a> and we'll join a call with your SIS team.</p>"""),

("sis", "sis-key", "How do I create or rotate the SIS API key?",
 "api key sis generate rotate x-api-key security credentials",
 """<ol>
<li>As an admin, go to <strong>Settings → 🔗 SIS Integration</strong>.</li>
<li>Click <strong>Generate API Key</strong> (or <strong>Rotate API Key</strong> if one exists).</li>
<li>Copy the key right away — it starts with <code>gf_live_</code> and is shown only once. Give it to your SIS team through a secure channel.</li>
</ol>
<p>Rotating immediately disables the old key. The page shows the key's first characters, the last sync time and how many graduates were synced, so you can confirm the connection is working.</p>
<p>Each sync names the ceremony by its <strong>Event ID</strong>, shown at the top of the event's page.</p>"""),

# ── STUDENT PORTAL ───────────────────────────────────────────────────────────
("student-portal", "portal-overview", "What can graduates do in their portal?",
 "portal features rsvp guests name slide stage pass regalia waitlist",
 """<p>The portal opens from the graduate's personal link — no account, password or app. It shows the ceremony date, venue and a countdown, plus <strong>📅 Add to Calendar</strong>.</p>
<ul>
<li><strong>My Info:</strong> RSVP (<em>✓ Yes, attending</em> / <em>✕ Cannot attend</em>), accessibility needs and the photo/video release.</li>
<li><strong>🎟 Guests:</strong> add guests and share their tickets.</li>
<li><strong>🎙 Name:</strong> record how to say their name.</li>
<li><strong>🖼 Slide:</strong> photo, degree, honors and a personal quote for the venue screen.</li>
<li><strong>🎫 Stage Pass:</strong> the QR code scanned as they cross the stage.</li>
<li><strong>🎓 Regalia:</strong> cap, gown, stole and other items, with pickup or shipping.</li>
<li><strong>📋 Waitlist:</strong> ask for extra guest tickets.</li>
</ul>"""),

("student-portal", "portal-link-problem", "A graduate says their portal link doesn't work",
 "portal link broken not working expired invalid resend",
 """<ol>
<li>Make sure they're opening the <strong>most recent</strong> link and the whole address was copied (links break when an email wraps them).</li>
<li>Find them on the <strong>Students</strong> page and click <strong>✉ Send</strong> to email a fresh copy, or <strong>📋 Copy</strong> and send it yourself.</li>
<li>If it still fails, have them try another browser or turn off private/incognito mode.</li>
</ol>
<p>Portal links don't expire. If the graduate can't be found on the Students page, they may not have been imported yet or may be attached to a different ceremony. Still stuck? Submit a ticket with their student ID.</p>"""),

("student-portal", "add-guests", "How do graduates add guests and send them tickets?",
 "guest add ticket share invite family send email text cancel allowance",
 """<ol>
<li>In the portal, open <strong>🎟 Guests</strong>. It shows how many guest tickets remain.</li>
<li>Type the guest's name and click <strong>Add Guest</strong>. Each guest gets their own ticket and QR code.</li>
<li>Click <strong>Share Ticket</strong> to copy the link, send it by email, or send it by text from the graduate's phone.</li>
</ol>
<p>A guest who can't come can be removed with <strong>Cancel</strong> (not after they've checked in); the ticket goes back to the graduate's allowance. If your ceremony uses guest seating, the seat number appears next to each guest as soon as it's assigned.</p>"""),

("student-portal", "rsvp-ada", "How do RSVP and accessibility requests work?",
 "rsvp attending cannot attend ada accessibility wheelchair accommodation",
 """<p>Graduates answer <strong>✓ Yes, attending</strong> or <strong>✕ Cannot attend</strong> in the <strong>My Info</strong> card and can change their answer until the ceremony.</p>
<p>The <strong>ADA / Accessibility Needs</strong> box lets them describe what they or their guests need. Guests with an accessibility need are seated in your accessible guest sections first, and requests appear on the graduate's reader card for your stage team.</p>"""),

("student-portal", "name-recording", "How do graduates record their name pronunciation?",
 "pronunciation name record audio microphone phonetic announcer",
 """<ol>
<li>In the portal, open <strong>🎙 Name</strong>.</li>
<li>Allow microphone access, record their name clearly, listen back, then click <strong>Submit Recording</strong>.</li>
</ol>
<p>The status shows <em>pending</em> until an admin reviews it under <strong>Pronunciation</strong>. If a recording is rejected, the graduate gets an email and can record again. On ceremony day the recording plays on the Venue Display when their stage pass is scanned.</p>
<p>No microphone? Any phone works — the portal link opens on the graduate's phone.</p>"""),

("student-portal", "slide-regalia", "How do the slide, regalia and waitlist tabs work?",
 "slide photo degree honors quote regalia cap gown size waitlist extra tickets request",
 """<ul>
<li><strong>🖼 Slide:</strong> upload a photo (JPG or PNG under 4 MB) and enter degree/program (required), department, honors and an optional quote, then <strong>Submit Slide</strong>. Admins approve it before it can appear on the Venue Display.</li>
<li><strong>🎓 Regalia:</strong> choose items and sizes, then pickup on campus or shipping. Your regalia team tracks each order from pending to picked up or shipped.</li>
<li><strong>📋 Waitlist:</strong> request 1–10 extra guest tickets with an optional reason. If the college grants the request, the extra tickets appear in the <strong>🎟 Guests</strong> tab ready to add.</li>
</ul>"""),

# ── GUEST TICKETS & WALLET ───────────────────────────────────────────────────
("tickets", "guest-ticket-page", "What does a guest receive?",
 "guest ticket page link qr code seat email",
 """<p>Each guest gets a personal ticket page (the link the graduate shares). It shows the ceremony, date and time, venue, the graduate they're with, their <strong>seat</strong> if assigned, and the QR code staff scan at the door. The page is branded with your college's logo, campus photo and colors.</p>
<p>From that page a guest can add the ticket to Apple Wallet or Google Wallet, download a PDF, add the ceremony to their calendar, or forward the ticket to someone else in their party.</p>"""),

("tickets", "wallet", "How do guests add their ticket to Apple Wallet or Google Wallet?",
 "apple wallet google wallet pass iphone android pkpass save",
 """<ul>
<li><strong>iPhone:</strong> open the ticket link in Safari and tap <strong>Add to Apple Wallet</strong>, then <strong>Add</strong>.</li>
<li><strong>Android:</strong> tap <strong>Save to Google Wallet</strong>, then <strong>Add</strong>. The guest may be asked to sign in to Google.</li>
<li><strong>Anything else:</strong> tap <strong>Download PDF Ticket</strong> and print it or keep it on the phone.</li>
</ul>
<p>The pass shows your college's logo and colors, the date and time, the guest's name, the graduate, the seat and section, and the QR code.</p>"""),

("tickets", "wallet-update", "A guest's seat or details changed — does their wallet pass update?",
 "wallet pass update change seat outdated old re-add",
 """<p>The ticket page and the QR code always show the latest details, and the QR code on an older pass keeps working — nobody is turned away because of an old pass.</p>
<p>To see a new seat or time on the pass itself:</p>
<ul>
<li><strong>Apple Wallet:</strong> remove the old pass, open the ticket link again and tap <strong>Add to Apple Wallet</strong>.</li>
<li><strong>Google Wallet:</strong> open the ticket link again and tap <strong>Save to Google Wallet</strong> — the saved pass refreshes.</li>
</ul>"""),

("tickets", "calendar-pdf", "How do guests add the ceremony to their calendar or print a ticket?",
 "calendar ics outlook google calendar apple calendar pdf print",
 """<p>On the ticket page, tap <strong>📅 Add to Calendar</strong> and choose Google Calendar, Apple Calendar (.ics) or Outlook. <strong>⬇ Download PDF Ticket</strong> produces a printable ticket with the QR code, seat and ceremony details.</p>"""),

("tickets", "forward-ticket", "Can a guest forward their ticket to someone else?",
 "forward share ticket email limit transfer",
 """<p>Yes — the ticket page has <strong>✉ Send by Email</strong> and <strong>💬 Send by Text</strong>. Each ticket admits one person, so forwarding is meant for handing a ticket to the right family member. To prevent abuse, a ticket can only be emailed a few times per day; the graduate can always re-share from their portal.</p>"""),

# ── SEATING ─────────────────────────────────────────────────────────────────
("seating", "guest-seating", "How do I give every guest an assigned seat?",
 "guest seating seat number section assign families together rows prefix",
 """<ol>
<li>Go to <strong>Seating</strong> and scroll to <strong>🎟 Guest seating</strong>.</li>
<li>Click <strong>+ Guest section</strong>. Enter the section name, seat letter(s) (for example <code>A</code> gives seats A1, A2, …), the number of seats and, if the section has rows, <strong>Seats per row</strong>.</li>
<li>Add as many sections as your venue needs.</li>
<li>Click <strong>Seat new guests</strong>.</li>
</ol>
<p>Each graduate's guests are seated <strong>side by side</strong> (for example A52, A53, A54) and never split across a row. Guests added later are seated next to their party automatically, and cancelled tickets free their seats.</p>
<p>The seat appears on the guest's ticket page, wallet pass, PDF and at check-in.</p>"""),

("seating", "accessible-seating", "How does accessible seating work?",
 "ada accessible wheelchair seating section accommodation",
 """<p>When adding a guest section, tick <strong>Accessible seating</strong>. Parties with an accessibility request are placed in accessible sections first, together. If the accessible sections are full, the party is still seated together elsewhere — add accessible seats and click <strong>Re-seat everyone</strong> to move them.</p>"""),

("seating", "seat-map", "How do I find a guest's seat or change the plan?",
 "seat map search find reseat re-seat everyone change section rename",
 """<ul>
<li><strong>Find someone:</strong> type a guest's name, a graduate's name or a seat (like <code>A52</code>) in the search box above the seat map. Click any seat to highlight the whole party.</li>
<li><strong>Change the plan:</strong> renaming a section or changing its seat letter updates every ticket in it. Deleting a section frees its seats so you can seat those guests again.</li>
<li><strong>Start over:</strong> <strong>Re-seat everyone</strong> clears guest seats and assigns them again, grouped by graduate. Do this before tickets go out, not on ceremony day.</li>
</ul>
<p>Graduate seating (where graduates sit) is managed separately in the same page with <strong>+ Add Section</strong> and <strong>+ Assign Seat</strong>.</p>"""),

# ── CHECK-IN ─────────────────────────────────────────────────────────────────
("checkin", "checkin-setup", "How do I set up guest check-in at the doors?",
 "check-in checkin scan qr door entrance staff phone tablet camera",
 """<p>No special hardware is needed — any phone, tablet or laptop with a camera.</p>
<ol>
<li>Each door volunteer signs in at <strong>app.gradfare.com</strong> with a staff account.</li>
<li>Open <strong>Check-in</strong> and tap <strong>Scan QR Code</strong>. Allow camera access.</li>
<li>Point the camera at the guest's QR code on their phone, wallet pass or printout.</li>
</ol>
<p>A successful scan shows the guest, the graduate and their seat so volunteers can direct them. If a code won't scan, type or paste the ticket code under <strong>or enter code manually</strong>.</p>
<p>Using an external USB camera? Pick it from the <strong>📷 Camera</strong> menu; GradFare remembers the choice on that device.</p>"""),

("checkin", "offline", "Can check-in work if the venue Wi-Fi drops?",
 "offline wifi internet no connection sync download tickets",
 """<p>Yes. Before doors open, in <strong>Check-in → Offline Mode</strong>, choose the ceremony and click <strong>Download Tickets for Offline</strong> on each device.</p>
<p>If the connection drops, the status bar switches to <strong>Offline mode</strong> and scans are checked against the downloaded list and queued. When the connection returns they sync automatically (or tap <strong>Sync now</strong>).</p>
<p>While offline, a device only knows about tickets scanned on that device — keep each entrance on its own device and reconnect as soon as possible.</p>"""),

("checkin", "scan-results", "What do the check-in results mean?",
 "already checked in ticket not found invalid cancelled duplicate scan error",
 """<ul>
<li><strong>Check-in successful</strong> — welcome the guest and direct them to their seat.</li>
<li><strong>Already checked in</strong> — this ticket was used earlier. Each ticket admits one person. Ask for the guest's name and check with the graduate if there's a mix-up.</li>
<li><strong>Ticket not found / cancelled</strong> — the code isn't a valid ticket for your college, or the graduate cancelled it. The graduate can issue a new ticket from their portal in under a minute if they still have tickets available.</li>
</ul>"""),

# ── LIVE STAGE ───────────────────────────────────────────────────────────────
("live-stage", "live-stage-setup", "How do I set up the Live Stage Display?",
 "live stage display venue screen projector hdmi scanner name announce setup",
 f"""<p>The Live Stage puts each graduate's name, photo and recorded pronunciation on the venue screen the moment their stage pass is scanned. Open the ceremony in <strong>Events</strong> — the <strong>LIVE STAGE</strong> row has the links you need.</p>
<ol>
<li><strong>Venue Display</strong> (screen computer): connect a laptop to the projector or screen by HDMI, open <strong>🖥 Venue Display</strong> in Chrome and click <strong>Start display</strong> — this goes full screen and turns on sound.</li>
<li><strong>Stage Scanner</strong> (at the stage steps): on a phone, tablet or laptop signed in to GradFare, open <strong>📷 Stage Scanner</strong> and tap <strong>Connect &amp; Start Scanning</strong>.</li>
<li>Scan each graduate's <strong>Stage Pass</strong> QR (in their portal, or the QR printed on their reader card). The screen updates within about a second.</li>
</ol>
<p>Streaming the ceremony? <strong>📺 Livestream Overlay</strong> gives a transparent name banner to add as a browser source in OBS or similar software.</p>
<p>Do a full test with two or three graduates the day before.</p>"""),

("live-stage", "display-look", "How do I brand the Venue Display?",
 "venue display branding logo background colors font customize timing",
 """<p>Go to <strong>Settings → 🖥 Venue Display</strong> for your college's default look, or use <strong>🎨 Customize display</strong> on a ceremony to change just that ceremony.</p>
<ul>
<li><strong>Look:</strong> campus background photo, logo, background, accent and text colors, font and a waiting-screen message.</li>
<li><strong>Timing:</strong> how long each name stays up, or keep each name until the next scan. Names are never cut off mid-pronunciation unless you choose otherwise.</li>
<li><strong>On screen:</strong> choose whether to show the photo, phonetic spelling, degree, honors and quote.</li>
</ul>
<p>Changes appear on connected screens immediately. Your logo, photo and colors are also used on guest ticket pages and wallet passes.</p>"""),

("live-stage", "display-not-updating", "The screen isn't updating when we scan — what do I check?",
 "stage display not updating frozen no sound audio troubleshooting",
 """<ol>
<li><strong>Is the scanner connected?</strong> The Stage Scanner should show the ceremony and a connected status. If not, tap <strong>✕ Disconnect</strong> and connect again.</li>
<li><strong>Is it the right QR?</strong> The stage scanner reads the graduate's <strong>Stage Pass</strong>, not a guest ticket.</li>
<li><strong>Refresh the display:</strong> press <strong>F5</strong> on the screen computer, then click <strong>Start display</strong> again. It reconnects on its own after short network drops.</li>
<li><strong>No sound?</strong> Sound only starts after <strong>Start display</strong> is clicked; check the laptop's volume and the HDMI audio output.</li>
<li><strong>No photo?</strong> Only approved slides are shown — check <strong>Slides</strong>.</li>
</ol>
<p>Still stuck during a ceremony? Call <a href="tel:+17038983835">(703) 898-3835</a> — application-down issues are answered within 15 minutes, 24/7.</p>"""),

# ── ADMIN & REPORTS ──────────────────────────────────────────────────────────
("admin", "approvals", "How do I approve slides and name recordings?",
 "approve reject slides pronunciation review bulk",
 """<ul>
<li><strong>Slides:</strong> filter by status, then <strong>✓ Approve</strong> or <strong>✕ Reject</strong>. When rejecting, tick what needs fixing (photo, degree, honors…) and the graduate is emailed. <strong>✓ Bulk Approve Pending</strong> clears the queue in one step.</li>
<li><strong>Pronunciation:</strong> press <strong>▶ Play</strong>, then approve or reject. A rejected recording is removed and the graduate is asked to record again.</li>
</ul>"""),

("admin", "notifications", "How do I email or text all graduates?",
 "notifications email sms text bulk message template reminder",
 """<ol>
<li>Go to <strong>Notifications</strong> and choose <strong>✉ Email</strong> or <strong>💬 SMS</strong>.</li>
<li>Pick the ceremony and a template — <strong>Portal Link</strong>, <strong>Ticket Confirm</strong>, <strong>Reminder</strong> (and <strong>Pronunciation Reminder</strong> for SMS) — or write your own.</li>
<li>Personalise with <code>{first_name}</code>, <code>{event_name}</code>, <code>{event_date}</code>, <code>{venue}</code> and <code>{portal_url}</code>, then send.</li>
</ol>
<p>Messages go to eligible graduates of that ceremony; guests receive their tickets from the graduate. <strong>Recent Sends</strong> shows what went out and any failures.</p>"""),

("admin", "waitlist", "How do I handle requests for extra tickets?",
 "waitlist lottery extra tickets grant deny request",
 """<p>Open <strong>Waitlist</strong>. For each request you can <strong>Grant</strong> (the graduate's allowance goes up and they add the guests themselves) or <strong>Deny</strong>.</p>
<p>More requests than seats? Click <strong>🎲 Run Lottery</strong> and enter how many extra tickets are available. GradFare picks winners at random and marks the rest as not selected. Let graduates know the outcome with a message from <strong>Notifications</strong>.</p>"""),

("admin", "exports", "How do I export students, tickets or attendance?",
 "export excel csv report attendance tickets students download",
 """<ul>
<li><strong>Event overview:</strong> <strong>⬇ Export Students Excel</strong> and <strong>⬇ Export Tickets Excel</strong> (tickets include seat and section).</li>
<li><strong>Analytics:</strong> <strong>Attendance CSV</strong> and <strong>Students CSV</strong>, plus attendance and readiness figures.</li>
</ul>
<p>Files open in Excel, Google Sheets and LibreOffice.</p>"""),

("admin", "reader-cards", "How do I print reader cards for the announcer?",
 "reader cards announcer print pdf index card pronunciation",
 """<p>Open the ceremony and click <strong>🖨 Print All Reader Cards</strong> (or use the <strong>Reader Cards</strong> tab). You get a PDF with one <strong>4×6-inch card</strong> per graduate, sorted by last name.</p>
<p>Each card shows the name to announce, pronouns, a <strong>SAY:</strong> phonetic line, degree, honors, any accessibility note and the graduate's stage QR code. Print them a day ahead so corrections can be made.</p>"""),

# ── SECURITY & DATA ──────────────────────────────────────────────────────────
("security", "data-location", "Where is our data stored and who can see it?",
 "data storage aws location ferpa privacy isolation tenant security",
 """<ul>
<li><strong>Location:</strong> GradFare runs on Amazon Web Services in the US East (N. Virginia) region. Data stays in the United States.</li>
<li><strong>Separation:</strong> each college's data is kept separate from every other college's, and that separation is checked on every request.</li>
<li><strong>In transit:</strong> all traffic uses HTTPS.</li>
<li><strong>Use:</strong> student data is used only to run your commencement. It is never sold or used for advertising.</li>
</ul>
<p>GradFare is built to support your FERPA obligations; we sign your institution's data-protection agreement on request.</p>"""),

("security", "access-sessions", "How are accounts and sessions protected?",
 "session timeout password policy login security sso saml cas",
 """<ul>
<li>Passwords are at least 8 characters; password-reset links expire after 1 hour.</li>
<li>Signing out ends the session on the server; resetting a password signs the account out everywhere.</li>
<li>Inactive sessions end after 30 minutes. Repeated wrong passwords pause sign-in for that account.</li>
<li>Staff only see the tools their role allows.</li>
</ul>
<p><strong>Campus single sign-on (SAML or CAS):</strong> admins can submit their identity-provider details under <strong>Settings → 🔐 Campus SSO</strong>. Our team then completes and tests the connection with your IT department.</p>"""),

("security", "data-end", "What happens to our data at the end of a contract?",
 "contract end data deletion export retention offboarding",
 """<p>Before the contract ends you can export your graduates, tickets and attendance at any time (see <em>How do I export students, tickets or attendance?</em>). On your written request we provide a full export and then delete your college's data within 30 days, and confirm the deletion in writing.</p>"""),
]
