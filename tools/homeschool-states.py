"""Writes Homeschool Made Easy's state law pages into byway-site/homeschool/states/.
Each state's facts were checked against its statute or regulation on CHECKED."""
import os, sys, html

OUT = sys.argv[1]
CHECKED = "December 11, 2026"
STORE = "https://apps.apple.com/app/homeschool-made-easy/id6841162162"
MAKER = "Homeschool Made Easy is made by a homeschooling family in Michigan, with a teacher in the house."

# Each state: name, slug, summary (hub line), lede, law (list of (heading, html)),
# app (list of html bullets), sources (list of (title, url)), extra (optional html).
STATES = []

def state(**kw):
    STATES.append(kw)

state(
    name="Pennsylvania", slug="pennsylvania",
    summary="A notarized affidavit by August 1, a portfolio, and an evaluator's certification by June 30.",
    desc="Pennsylvania's home education law in plain words: the August 1 affidavit, 180 days or 900 and 990 hours, the portfolio, tests in grades 3, 5 and 8, and the evaluator's certification by June 30.",
    lede="Pennsylvania asks more of homeschooling families than most states: a yearly affidavit, a portfolio kept through the year, and an evaluator's review every year. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Who can teach", "<p>The <strong>supervisor</strong>: a parent, guardian or person with legal custody who has a high school diploma or its equivalent. The supervisor certifies that they, every adult living in the home and anyone with legal custody haven't been convicted of the offenses the law lists within the last five years.</p>"),
        ("Notice", "<p>A <strong>notarized affidavit</strong> to the superintendent of your school district, before you start and then every year by <strong>August 1</strong>. It names the supervisor and each child with their age, gives the address and phone number, says the required subjects are taught in English with an outline of educational objectives by subject, and includes evidence of immunization and the health services required for the child's age or grade. (The outline can't be used to judge whether you're complying.)</p>"),
        ("Time", "<p><strong>180 days</strong> of instruction, or <strong>900 hours</strong> a year at the elementary level and <strong>990 hours</strong> at the secondary level.</p>"),
        ("Subjects", "<p><strong>Elementary:</strong> English (spelling, reading and writing), arithmetic, science, geography, the history of the United States and Pennsylvania, civics, safety education (including fire prevention), health and physiology, physical education, music and art.</p><p><strong>Secondary:</strong> English (language, literature, speech and composition), science, geography, social studies (civics, world history, and the history of the United States and Pennsylvania), mathematics (general mathematics, algebra and geometry), art, music, physical education, health and safety education.</p>"),
        ("Records: the portfolio", "<p>For each child, a portfolio of:</p><ul><li>a <strong>log, made at the time of instruction</strong>, naming by title the reading materials used;</li><li><strong>samples</strong> of any writings, worksheets, workbooks or creative materials used or made by the child;</li><li>in <strong>grades 3, 5 and 8</strong>, results of a nationally normed standardized test in reading or language arts and mathematics (from the Department of Education's list) or of the statewide tests. A parent may not give the test.</li></ul>"),
        ("Evaluation", "<p>Every year an <strong>evaluator</strong> interviews your child, reviews the portfolio and certifies in writing whether an appropriate education is occurring. The evaluator is a Pennsylvania-certified teacher, a nonpublic school teacher or administrator with two years' experience in the last ten, or a licensed clinical or school psychologist (or someone else, with the superintendent's consent first), and never the supervisor or their spouse. You send <strong>the evaluator's certification</strong>, not the portfolio, to the superintendent by <strong>June 30</strong>.</p>"),
        ("If there's a concern", "<p>If the certification is late, or the superintendent has a reasonable belief that an appropriate education isn't occurring, they write by certified mail; you then have 10 days (a late certification) or 30 days to send one. If it doesn't come, there is a hearing before an impartial examiner, who can agree a remedial plan that keeps the program going.</p>"),
        ("High school", "<p>To graduate: four years of English, three of mathematics, three of science, three of social studies and two of arts and humanities. The supervisor can award a diploma on the Department of Education's form, signed by the twelfth-grade evaluator.</p>"),
    ],
    app=[
        "<strong>The log of reading:</strong> each day's reading is logged with the book's title and how far they read, and each month's is kept as a PDF: a log made at the time, as the law asks.",
        "<strong>Samples of work:</strong> scan worksheets, writing and projects as you go; each is saved as a dated PDF by subject.",
        "<strong>Days and hours:</strong> any day with work logged counts as a day of school, and time noted on work counts toward each subject's hours, so you can show 180 days or 900 and 990 hours.",
        "<strong>Test results</strong> in grades 3, 5 and 8: scan the score report in as an assignment, and it goes in the portfolio with the rest.",
        "<strong>For the evaluator:</strong> the year-end portfolio puts the year in one PDF, with a cover and contents, attendance, the reading list, every assignment by subject and your observations, ready to share before the interview.",
        "<strong>High school:</strong> courses, credits and grades make a one-page transcript.",
    ],
    sources=[
        ("24 P.S. § 13-1327.1, Home education program (Pennsylvania General Assembly)", "https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1949/0/0014.013.000.027.001..HTM"),
        ("Home Education and Private Tutoring (Pennsylvania Department of Education)", "https://www.pa.gov/agencies/education/programs-and-services/instruction/elementary-and-secondary-education/home-education-and-private-tutoring"),
    ],
)

state(
    name="Colorado", slug="colorado",
    summary="A notice 14 days before starting and every year, 172 days, and a test or evaluation in grades 3, 5, 7, 9 and 11.",
    desc="Colorado's home-based education law in plain words: the yearly notice, 172 days of about four hours, the subjects, records kept for good, and the test or evaluation in grades 3, 5, 7, 9 and 11.",
    lede="Colorado asks for a notice each year, records you keep for good, and a test or evaluation every other year. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Who can teach", "<p>A parent or guardian, or an adult relative the parent chooses. No teaching license is needed.</p>"),
        ("Notice", "<p>A written notice to <strong>a school district in Colorado</strong> (any district) <strong>14 days before</strong> you start, and <strong>every year after</strong> while you continue. It gives only each child's <strong>name, age, place of residence and number of hours of attendance</strong>. It isn't needed until your child is 6, or after they're 16. A child who was habitually truant in their last six months at school needs a written description of the curriculum sent with the notice.</p>"),
        ("Time", "<p><strong>At least 172 days</strong> of instruction a year, averaging <strong>four instructional hours a day</strong>.</p>"),
        ("Subjects", "<p>At least <strong>reading, writing and speaking, mathematics, history, civics, literature, science</strong>, and regular instruction in <strong>the Constitution of the United States</strong>.</p>"),
        ("Records", "<p>You keep your child's records <strong>for good</strong>, including <strong>attendance</strong>, <strong>test and evaluation results</strong> and <strong>immunization records</strong>. The district that received your notice can ask to see them, with 14 days' written notice, only if its superintendent has probable cause to believe the program isn't following the law.</p>"),
        ("Testing or evaluation", "<p>In <strong>grades 3, 5, 7, 9 and 11</strong>, either a <strong>nationally standardized achievement test</strong>, or an evaluation of your child's progress by a <strong>qualified person</strong> you choose: a licensed teacher, a teacher at an independent or parochial school, a licensed psychologist, or someone with a graduate degree in education. Send the results to the district that received your notice, or to an independent or parochial school in Colorado (then tell the district its name).</p>"),
        ("If there's a concern", "<p>A composite test score <strong>above the 13th percentile</strong> keeps the exemption. At or below it, your child is first given the chance to retest (another version of the test, or another approved test you choose); if the score stays there, or an evaluation shows your child isn't making sufficient progress for their ability, the district requires them to attend a school until the next testing period.</p>"),
        ("Returning to school", "<p>The district may test your child to place them in the right grade, with your consent, and accepts your transcripts for credit unless its testing doesn't bear them out.</p>"),
    ],
    app=[
        "<strong>Days and hours:</strong> any day with work logged counts as a day of school, and time noted on work and reading adds up by subject; the attendance PDF shows the year's days and hours, for the 172 days and for your notice.",
        "<strong>Records for good:</strong> everything is kept as PDFs and plain files in your own iCloud Drive, year after year, not in an account that could go away.",
        "<strong>Test and evaluation results:</strong> scan them in as an assignment, so they're kept with the year.",
        "<strong>For a qualified person:</strong> the year-end portfolio puts the year in one PDF, with attendance, the reading list, every assignment by subject and your observations.",
        "<strong>Transcripts:</strong> from 7th grade, courses, credits and grades make a one-page transcript with the GPA.",
    ],
    sources=[
        ("C.R.S. 22-33-104.5, Home-based education, as reprinted (unofficially) by the Colorado Department of Education", "https://ed.cde.state.co.us/choice/homeschool-law"),
    ],
)

state(
    name="Florida", slug="florida",
    summary="A notice within 30 days, a portfolio kept two years, and an evaluation filed every year.",
    desc="Florida's home education law in plain words: the notice of intent, the portfolio kept for two years, and the annual educational evaluation filed with the superintendent.",
    lede="Florida asks for a notice when you start, a portfolio you keep yourself, and an evaluation once a year. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Who can teach", "<p>A parent. A Florida teaching certificate isn't required.</p>"),
        ("Notice", "<p>A written <strong>notice of intent</strong>, signed by a parent, to the school superintendent of the county you live in, <strong>within 30 days</strong> of starting: the full legal names, addresses and birthdates of the children. The superintendent registers the program on receipt and can't ask for more unless your child takes part in a district program or service. When the program ends, file a <strong>notice of termination</strong> within 30 days, with the year's evaluation.</p>"),
        ("Time and subjects", "<p>The law sets no number of days or hours (a home education program is excluded from the requirements of a school day), and no list of subjects.</p>"),
        ("Records: the portfolio", "<p>You keep a portfolio, and you decide what goes in it. It holds:</p><ul><li>a <strong>log of educational activities, made at the time of instruction</strong>, naming by title any reading materials used;</li><li><strong>samples</strong> of any writings, worksheets, workbooks or creative materials used or made by your child.</li></ul><p>Keep it for <strong>two years</strong>. The superintendent may ask to see it with 15 days' written notice, but doesn't have to.</p>"),
        ("Evaluation", "<p>Every year, an evaluation showing progress at a level in keeping with your child's ability, <strong>filed with the superintendent's office</strong>. You choose one:</p><ul><li>a Florida-certified teacher you choose reviews the portfolio and talks with your child;</li><li>a nationally normed achievement test, given by a certified teacher;</li><li>a state student assessment, given by a certified teacher where the district approves;</li><li>an evaluation by a licensed psychologist;</li><li>another valid measure you and the superintendent agree on.</li></ul>"),
        ("If there's a concern", "<p>If the evaluation doesn't show progress in keeping with your child's ability, the superintendent tells you in writing, and you have a year of remedial instruction before your child is evaluated again.</p>"),
    ],
    app=[
        "<strong>The log:</strong> lessons ticked off, assignments, reading (with each book's title) and observations are all dated as you go, and each month's summary gathers them: a log made at the time.",
        "<strong>Samples of work:</strong> scan worksheets, writing and projects; each is saved as a dated PDF by subject.",
        "<strong>For the evaluator:</strong> the year-end portfolio puts the year in one PDF, with a cover and contents, attendance, the reading list, every assignment by subject and your observations.",
        "<strong>Two years and more:</strong> everything stays in your own iCloud Drive as PDFs and plain files, for as long as you keep them.",
    ],
    sources=[
        ("Section 1002.41, Florida Statutes, Home education programs (The Florida Senate)", "https://www.flsenate.gov/Laws/Statutes/2026/1002.41"),
        ("Home Education (Florida Department of Education)", "https://www.fldoe.org/schools/school-choice/other-school-choice-options/home-edu/"),
    ],
)

state(
    name="Maryland", slug="maryland",
    summary="A form 15 days before starting, a portfolio, and up to three reviews a year.",
    desc="Maryland's home instruction rules in plain words: the notification form, the yearly verification, the portfolio and the school system's reviews, under COMAR 13A.10.01.",
    lede="Maryland asks for a portfolio that a reviewer from your school system (or a supervising school) looks over during the year. Here is what the regulation asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Notice", "<p>A signed statement on the State Department of Education's form, to your local superintendent <strong>at least 15 days before</strong> you start. Then, <strong>every year before the school year begins</strong>, verify that you're continuing, with the superintendent or with your supervising school. Tell them if your child's status changes during the year.</p>"),
        ("Two ways to be supervised", "<p>By your <strong>local school system</strong>, with portfolio reviews (below), or by a <strong>supervising nonpublic school or church</strong> (an \"umbrella\"), which sets its own way of overseeing your teaching.</p>"),
        ("Time and subjects", "<p>No set number of days or hours: instruction must be <strong>regular and thorough</strong>, on a regular basis during the school year, in the studies usually taught to children of the same age, including <strong>English, mathematics, science, social studies, art, music, health and physical education</strong>.</p>"),
        ("Records: the portfolio", "<p>A portfolio that shows regular, thorough instruction in those subjects, with relevant materials <strong>such as instructional materials, reading materials, and examples of your child's writings, worksheets, workbooks, creative materials and tests</strong>. For college courses your child takes, a report card or transcript can stand in for the portfolio for those courses.</p>"),
        ("Reviews", "<p>A representative of the school system reviews the portfolio and discusses the program with you, at the end of each of its semesters, at a time and place you both agree on, and <strong>no more than three times a year</strong>. The school system can't add requirements of its own.</p>"),
    ],
    app=[
        "<strong>Every subject covered:</strong> each child has their own subjects, so assignments, reading, time and observations are kept under English, mathematics, science, social studies, art, music, health and physical education.",
        "<strong>Examples of work:</strong> scan worksheets, writing, tests and projects; each is saved as a dated PDF by subject.",
        "<strong>Reading materials:</strong> the reading log keeps each book and each day's reading.",
        "<strong>For a review:</strong> each month's summary shows attendance, assignments by subject, the books read and your observations, and the portfolio gathers the year so far in one PDF to share or bring.",
    ],
    sources=[
        ("COMAR 13A.10.01.01, Home Instruction Program (Library of Maryland Regulations)", "https://regs.maryland.gov/us/md/exec/comar/13A.10.01.01"),
        ("Home Instruction (Maryland State Department of Education)", "https://marylandpublicschools.org/about/Pages/DSFSS/SSSP/HomeInstruction/index.aspx"),
    ],
)

state(
    name="Michigan", slug="michigan",
    summary="No notice, tests or hours for most families: an organized program in nine subjects.",
    desc="Michigan's homeschool law in plain words: the (3)(f) home education exemption, its nine subjects, and why records are still worth keeping.",
    lede="Michigan asks very little of homeschooling families, and that's worth saying plainly: under the usual option there's nothing to file and no test to take. Here is what the law asks, and why keeping records is still a good idea.",
    law=[
        ("Two options", "<p>Michigan's compulsory attendance law, MCL 380.1561, exempts a child taught at home under subsection <strong>(3)(f)</strong>, the one most families use, or under <strong>(3)(a)</strong>, as a state-approved nonpublic school, or both.</p>"),
        ("Under (3)(f)", "<p>Your child is educated at home by a <strong>parent or legal guardian</strong> in <strong>an organized educational program</strong> in <strong>reading, spelling, mathematics, science, history, civics, literature, writing and English grammar</strong>. The law sets no notice to file, no number of days or hours, no test or evaluation, no records to keep and no qualifications beyond being the parent or guardian.</p>"),
        ("Under (3)(a)", "<p>A home school run as a nonpublic school teaches subjects comparable to those taught in the public schools to children of the same age and grade, and comes with the rules for nonpublic schools, including teachers' qualifications. The Michigan Department of Education explains them.</p>"),
    ],
    extra="<h2>Why keep records anyway</h2><p>Nothing in the law asks for them, but records help when it matters: a child returning to school is placed by the district, a high schooler applying to college needs a transcript, and an \"organized educational program\" is easiest to show when it's written down. Families make their own transcripts.</p>",
    app=[
        "<strong>The nine subjects:</strong> give each child the subjects the law names, and assignments, reading, time and observations are kept under each.",
        "<strong>An organized program, written down:</strong> plan lessons, tick them off, scan work as it's done, and log reading by title; each month's summary gathers it.",
        "<strong>Returning to school, or college:</strong> the year-end portfolio puts a year in one PDF, and from 7th grade, courses, credits and grades make a one-page transcript with the GPA.",
        "<strong>Private, as Michigan's law is:</strong> no account, nothing collected, everything in your own iCloud Drive.",
    ],
    sources=[
        ("MCL 380.1561, Compulsory attendance (Michigan Legislature)", "https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1561"),
        ("Exemption (f) Home School (Michigan Department of Education)", "https://www.michigan.gov/mde/services/flexible-learning/options/nonpub-home/home-school-information/exemption-f-home-school"),
    ],
)

state(
    name="North Carolina", slug="north-carolina",
    summary="A notice of intent, attendance and immunization records, and a standardized test every year.",
    desc="North Carolina's home school law in plain words: the notice of intent, the nine-month schedule, attendance and immunization records, and the yearly standardized test.",
    lede="In North Carolina a home school is a small nonpublic school, with three kinds of records to keep and a test every year. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("What a home school is", "<p>A nonpublic school of the children of <strong>no more than two families or households</strong>, where the parents decide what is taught and teach it. It chooses to run under the rules for religious schools (Part 1) or non-religious schools (Part 2) of the law, and the Division of Non-Public Education (in the Department of Administration) oversees it.</p>"),
        ("Who can teach", "<p>The people teaching must have at least a <strong>high school diploma</strong> or its equivalent.</p>"),
        ("Notice", "<p>A <strong>notice of intent</strong> to the Division of Non-Public Education with the school's name and address and the name of its owner and chief administrator. Tell the Division when the school closes.</p>"),
        ("Time", "<p>A regular schedule, apart from reasonable holidays and vacations, during <strong>at least nine calendar months</strong> of the year.</p>"),
        ("Records", "<p>For each student, <strong>attendance records</strong> and <strong>immunization records</strong> for each year, and the <strong>results of the yearly test</strong>, kept available for the Division's yearly inspection for one year after testing.</p>"),
        ("Testing", "<p>A <strong>nationally standardized test</strong> (or an equivalent nationally standardized measure) <strong>every year</strong>, measuring achievement in English grammar, reading, spelling and mathematics. (For ninth grade the law also allows a test of verbal and quantitative skills.) The results are kept at the home school.</p>"),
    ],
    app=[
        "<strong>Attendance:</strong> any day with work logged counts as a day of school; mark field trips, sick days and breaks by hand. Each school year's attendance is a PDF with a calendar for each month, showing the nine months.",
        "<strong>Test results:</strong> scan the score report in as an assignment, so it's kept with the year's records.",
        "<strong>More than the law asks:</strong> assignments, reading, hours and grades make a portfolio and, from 7th grade, a transcript, which help when a child returns to school or applies to college.",
    ],
    sources=[
        ("G.S. 115C, Article 39: Nonpublic Schools, including §§ 115C-548, -549, -552 and -563 to -565 (North Carolina General Assembly)", "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_115C/Article_39.html"),
        ("Home Schools: Requirements and Recommendations (Division of Non-Public Education)", "https://www.doa.nc.gov/divisions/non-public-education/home-schools/requirements-recommendations"),
    ],
)

state(
    name="Ohio", slug="ohio",
    summary="A notice to the superintendent each year by August 30; no hours or assessment since 2023.",
    desc="Ohio's home education law in plain words, as rewritten in 2023: the notice by August 30 and the required subjects, with no hours or assessment.",
    lede="Ohio's home education law was rewritten in 2023 (House Bill 33): the hours and the yearly assessment are gone, and what's left is a short notice. Here is what the law asks now.",
    law=[
        ("Notice", "<p>A notice to the superintendent of your school district <strong>within five calendar days</strong> of starting home education, moving into a new district or withdrawing from a school, and then <strong>by August 30 each year</strong>. It gives your name and address, your child's name, and an assurance that your child will be taught the required subjects. The exemption takes effect as soon as the superintendent receives it, and they acknowledge it in writing within 14 days.</p>"),
        ("Subjects", "<p><strong>English language arts, mathematics, science, history, government and social studies.</strong></p>"),
        ("Time, records and assessment", "<p>The law sets none: no hours, no records to keep, no assessment, and no qualifications for parents. (Older pages that mention 900 hours and an assessment describe the rules before 2023.)</p>"),
        ("Returning to school", "<p>A child enrolling in a public school after home education is placed in the appropriate grade by the district's policies.</p>"),
    ],
    extra="<h2>Why keep records anyway</h2><p>The law no longer asks for them, but a record of the subjects taught is your answer if anyone questions whether they were, and it helps your child's placement if they return to school and their applications for college.</p>",
    app=[
        "<strong>The six subjects:</strong> give each child the subjects the law names, and their work, reading and time are kept under each.",
        "<strong>Returning to school, or college:</strong> the year-end portfolio puts a year in one PDF, and from 7th grade, courses, credits and grades make a one-page transcript.",
        "<strong>Nothing to file:</strong> everything stays as PDFs in your own iCloud Drive, for you, unless you choose to share it.",
    ],
    sources=[
        ("Ohio Revised Code 3321.042, Home education (Ohio Laws)", "https://codes.ohio.gov/ohio-revised-code/section-3321.042"),
        ("Home Schooling (Ohio Department of Education and Workforce)", "https://education.ohio.gov/Topics/Ohio-Education-Options/Home-Schooling"),
    ],
)

state(
    name="South Carolina", slug="south-carolina",
    summary="Three options; two of them ask for a plan book, a portfolio and progress reports.",
    desc="South Carolina's three homeschool options in plain words: district approval, SCAIHS and the Option 3 associations, with the plan book, portfolio and semiannual progress report.",
    lede="South Carolina has three ways to homeschool, and the first and third ask for the same kind of records: a plan book, a portfolio and progress reports twice a year. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Option 1: approved by your school district", "<p>Your district's board of trustees approves the program (S.C. Code § 59-65-40). The parent has a high school diploma or GED and has passed the basic skills examination, or has a bachelor's degree. Instruction is <strong>at least four and a half hours a day</strong> (not counting lunch and recess) and <strong>180 days a year</strong>. You keep, for inspection on reasonable notice by the district, <strong>a plan book, diary or other written record</strong> of the subjects taught and activities, <strong>a portfolio of samples</strong> of your child's work, and <strong>a record of evaluations</strong> of their progress, and you <strong>submit a semiannual progress report</strong>, with attendance and an assessment of progress in each basic area, to the district. Your child takes the annual statewide tests, given by a certified district employee.</p>"),
        ("Option 2: SCAIHS", "<p>Membership in the South Carolina Association of Independent Home Schools, and keeping to its academic standards (§ 59-65-45).</p>"),
        ("Option 3: an association of 50 or more", "<p>Membership in an association for home schools with at least 50 members, and keeping to its standards (§ 59-65-47). The State Department of Education reviews each year that the association asks at least that: the parent has a high school diploma or GED; the year is <strong>at least 180 days</strong>; and the parent keeps <strong>a plan book, diary or other record</strong> of subjects taught and activities, <strong>a portfolio of samples</strong> of the student's work, and <strong>a semiannual progress report</strong> with attendance records and documentation of progress in each basic area. The association reports the number and grade level of its children to their districts by January 30.</p>"),
        ("Subjects (Options 1 and 3)", "<p><strong>Reading, writing, mathematics, science and social studies</strong>, and in grades 7 to 12, <strong>composition and literature</strong>.</p>"),
    ],
    app=[
        "<strong>The plan book:</strong> plan lessons by day, a single lesson or a numbered series, and tick them off; with assignments, reading and observations, every day shows what was taught.",
        "<strong>The portfolio:</strong> scan samples of work as you go; each is saved as a dated PDF by subject, and the year-end portfolio gathers them in one PDF.",
        "<strong>Progress reports:</strong> each month's summary shows attendance, assignments and grades by subject, the books read and your observations; six of them are the material for a semiannual report.",
        "<strong>180 days:</strong> any day with work logged counts as a day of school, and the attendance PDF counts the year's days (and hours, if you note time).",
    ],
    sources=[
        ("S.C. Code Title 59, Chapter 65, §§ 59-65-40, -45 and -47 (South Carolina Legislature)", "https://www.scstatehouse.gov/code/t59c065.php"),
        ("Home Schooling (South Carolina Department of Education)", "https://ed.sc.gov/districts-schools/state-accountability/home-schooling/"),
    ],
)

state(
    name="Virginia", slug="virginia",
    summary="A notice by August 15 each year, and evidence of progress by August 1.",
    desc="Virginia's home instruction law in plain words: who can teach, the notice by August 15, and the test score or evaluation due by August 1.",
    lede="Virginia asks for a notice each August and evidence of progress at the end of each year, by a test score or an evaluation. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Who can teach", "<p>A parent who has a <strong>high school diploma</strong>; or is a teacher with the Board of Education's qualifications; or provides a program of study or curriculum (by correspondence, distance learning or any other way); or gives evidence of being able to provide an adequate education. It applies to children who are 5 by September 30 and not yet 18.</p>"),
        ("Notice", "<p>Every year, by <strong>August 15</strong>, notify your division superintendent: a list of the subjects to be studied that year, and evidence of meeting one of the qualifications above. Starting after the school year has begun, or moving in, notify as soon as you can and send the rest within 30 days.</p>"),
        ("Time, subjects and records", "<p>The law sets no number of days or hours, no list of subjects beyond the one you give, and no records to keep.</p>"),
        ("Evidence of progress", "<p>By <strong>August 1</strong> after each school year, one of:</p><ul><li>a composite score <strong>in or above the fourth stanine</strong> on any nationally normed standardized achievement test, or an equivalent ACT, SAT or PSAT score;</li><li>an <strong>evaluation letter</strong> from someone licensed to teach in any state, or with a master's degree or higher in an academic discipline, who knows your child's progress, saying they're making adequate progress;</li><li>a report card or transcript from a college, a college distance learning program or a home-education correspondence school.</li></ul><p>It isn't required for children under 6 on September 30.</p>"),
        ("If there's a concern", "<p>Without that evidence, the program may be put on probation for a year, with a remediation plan. You can appeal the superintendent's decision to an independent hearing officer within 30 days.</p>"),
        ("Privacy", "<p>The school division may not share what you give it to meet this law outside the division without your written consent.</p>"),
    ],
    extra="<p>Virginia also has a separate religious exemption from school attendance (§ 22.1-254); this page is about home instruction.</p>",
    app=[
        "<strong>For an evaluation letter:</strong> the year-end portfolio puts the year in one PDF, with attendance, the reading list, every assignment by subject with grades, and your observations: what an evaluator needs to know your child's progress.",
        "<strong>Your list of subjects:</strong> give each child the subjects you list in your notice, and everything logged is kept under them.",
        "<strong>Test scores:</strong> scan the score report in as an assignment, so it's with the year's records.",
        "<strong>Private, as Virginia's law is:</strong> no account, nothing collected, everything in your own iCloud Drive.",
    ],
    sources=[
        ("Code of Virginia § 22.1-254.1, Requirements for home instruction (Virginia Law)", "https://law.lis.virginia.gov/vacode/title22.1/chapter14/section22.1-254.1/"),
        ("Home Instruction (Virginia Department of Education)", "https://www.doe.virginia.gov/parents-students/for-parents/home-instruction"),
    ],
)

state(
    name="Washington", slug="washington",
    summary="A declaration of intent by September 15, and a test or written assessment every year.",
    desc="Washington's home-based instruction law in plain words: the declaration of intent, parent qualifications, the hours, the subjects, and the annual test or assessment.",
    lede="Washington asks for a declaration each year, a parent who qualifies, and a test or written assessment once a year that you keep. Here is what the law asks, in plain words, and how to keep it without a binder.",
    law=[
        ("Who", "<p>Children from <strong>8 to 18</strong>. The parent teaches only their own children, and either is supervised by a certificated teacher (planning together, an average of an hour a week of contact each month, and an evaluation of progress), or has <strong>45 college-level quarter credit hours</strong> (or the same in semester hours) or a course in home-based instruction, or is deemed qualified by the local superintendent.</p>"),
        ("Notice", "<p>A signed <strong>declaration of intent</strong> every year, by <strong>September 15</strong> (or within two weeks of the start of any public school quarter, trimester or semester), to the superintendent of your district, in the format the state superintendent sets.</p>"),
        ("Time", "<p>Hours equal to those set for approved private schools: <strong>180 days</strong> or the equivalent in hours, an average of <strong>1,000 hours</strong> a year for grades 1 to 12. The law says these rules are to be read liberally, as home-based instruction is less structured than a classroom.</p>"),
        ("Subjects", "<p>Planned and supervised instruction in <strong>occupational education, science, mathematics, language, social studies, history, health, reading, writing, spelling</strong>, and the development of an appreciation of <strong>art and music</strong>.</p>"),
        ("Assessment", "<p>Every year, either a <strong>standardized achievement test</strong> approved by the State Board of Education, given by a qualified person, or a <strong>written assessment</strong> of your child's academic progress by a certificated person currently working in education. It becomes part of your child's permanent records; you keep it, and don't send it to the district. If it shows your child isn't making reasonable progress, you make a good faith effort to remedy it.</p>"),
        ("Records when your child transfers", "<p>If your child moves to a school, you send their test scores or assessments, immunization records and any other records you keep of their instruction.</p>"),
    ],
    app=[
        "<strong>Hours:</strong> note time on assignments and reading, or log time on its own; the year's hours by subject are on the attendance PDF.",
        "<strong>Every subject:</strong> give each child the subjects the law names, and their work, reading and time are kept under each.",
        "<strong>For a written assessment:</strong> the year-end portfolio puts the year in one PDF, with attendance, the reading list, every assignment by subject and your observations.",
        "<strong>The permanent record:</strong> scan the test results or the assessment in, and they're kept with the year, ready to send to a school if your child transfers.",
    ],
    sources=[
        ("RCW 28A.225.010, Attendance mandatory; home-based instruction (Washington State Legislature)", "https://app.leg.wa.gov/RCW/default.aspx?cite=28A.225.010"),
        ("RCW 28A.200.010, Home-based instruction: duties of parents", "https://app.leg.wa.gov/RCW/default.aspx?cite=28A.200.010"),
        ("RCW 28A.195.010, Private schools: the minimum school year", "https://app.leg.wa.gov/RCW/default.aspx?cite=28A.195.010"),
        ("Home-Based Instruction (Office of Superintendent of Public Instruction)", "https://ospi.k12.wa.us/student-success/learning-alternatives/home-based-instruction"),
    ],
)

# Department pages that turn away automated browsers, so they couldn't be checked on CHECKED;
# the statutes are linked instead. (Maryland's now lives at msde.maryland.gov.)
UNCHECKED = ("marylandpublicschools.org", "doe.virginia.gov", "fldoe.org")
for s_ in STATES:
    s_["sources"] = [x for x in s_["sources"] if not any(h in x[1] for h in UNCHECKED)]
STATES.sort(key=lambda s: s["name"])
e = html.escape

def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="apple-itunes-app" content="app-id=6841162162">
  <link rel="stylesheet" href="/doc.css">
  <link rel="icon" href="/images/homeschool-icon.png">
</head>
<body>
  <main>
"""

TAIL = f"""
    <footer>{MAKER} <a href="/homeschool/">Homeschool Made Easy</a> · <a href="/homeschool/privacy/">Privacy</a> · <a href="/homeschool/support/">Help</a></footer>
  </main>
</body>
</html>
"""

CARE = f"""<p class="note"><em>Checked against the law on {CHECKED}.</em> This is a plain summary to help you keep good records, not legal advice. Laws change, and districts sometimes read them differently: read the law itself (linked below), and for questions about your family, ask your state's homeschool association or the state's education department.</p>"""

def page(s):
    out = head(f"{s['name']} homeschool law, in plain words · Homeschool Made Easy", s["desc"])
    out += '    <p class="back"><a href="/homeschool/states/">← Homeschool law by state</a></p>\n'
    out += f"    <h1>Homeschooling in {e(s['name'])}</h1>\n"
    out += f'    <p class="lede">{e(s["lede"])}</p>\n'
    out += "    " + CARE + "\n"
    out += "\n    <h2>What the law asks</h2>\n"
    for h, body in s["law"]:
        out += f"    <h3>{e(h)}</h3>\n    {body}\n"
    if s.get("extra"):
        out += "\n    " + s["extra"] + "\n"
    out += "\n    <h2>Keeping the records with Homeschool Made Easy</h2>\n"
    out += "    <p>Homeschool Made Easy, for iPhone and iPad, keeps your children's work, reading, attendance and your observations as PDFs in your own iCloud Drive, so the records build themselves as you teach.</p>\n    <ul>\n"
    for b in s["app"]:
        out += f"      <li>{b}</li>\n"
    out += "    </ul>\n"
    out += f'    <p>No account, nothing collected, and no subscription: 30 days free, then $19.99 once. <a href="{STORE}">Get it on the App Store</a>.</p>\n'
    out += "\n    <h2>The law itself</h2>\n    <ul>\n"
    for t, u in s["sources"]:
        out += f'      <li><a href="{e(u)}">{e(t)}</a></li>\n'
    out += "    </ul>\n"
    out += "    <p>Something here out of date? Write to <a href=\"mailto:jgiampa@kananunlimited.com\">jgiampa@kananunlimited.com</a> and we'll put it right.</p>\n"
    return out + TAIL

def hub():
    out = head("Homeschool law by state, in plain words · Homeschool Made Easy",
               "What each state's homeschool law asks of families, in plain words, checked against the law itself: notices, days and hours, subjects, records, portfolios and evaluations.")
    out += '    <p class="back"><a href="/homeschool/">← Homeschool Made Easy</a></p>\n'
    out += "    <h1>Homeschool law by state</h1>\n"
    out += '    <p class="lede">What your state asks of homeschooling families, in plain words: what to file and when, how many days or hours, which subjects, what records to keep, and how progress is checked. Each page is checked against the law itself, with links to it.</p>\n'
    out += "    <ul>\n"
    for s in STATES:
        out += f'      <li><a href="/homeschool/states/{s["slug"]}/"><strong>{e(s["name"])}</strong></a>: {e(s["summary"])}</li>\n'
    out += "    </ul>\n"
    out += "    <p>More states are on the way. Is yours missing? Write to <a href=\"mailto:jgiampa@kananunlimited.com\">jgiampa@kananunlimited.com</a>.</p>\n"
    out += f"    <p><em>Checked against the law on {CHECKED}.</em> These are plain summaries to help you keep good records, not legal advice.</p>\n"
    out += f'\n    <h2>Records that keep themselves</h2>\n    <p>Homeschool Made Easy, for iPhone and iPad, turns your children\'s work, reading, attendance and your observations into PDFs for an evaluator, kept in your own iCloud Drive. No account, nothing collected, and no subscription: 30 days free, then $19.99 once. <a href="{STORE}">Get it on the App Store</a>.</p>\n'
    return out + TAIL

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w").write(hub())
for s in STATES:
    d = os.path.join(OUT, s["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(s))
print(len(STATES), "states")
