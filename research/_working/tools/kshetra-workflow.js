export const meta = {
  name: 'ek-kshetra-shodh',
  description: 'एक क्षेत्र का पूरा शोध: मुख्य सहायक, तीन जाँचकर्ता, सुधार और दोबारा जाँच',
  phases: [
    { title: 'शोध', detail: 'एक मुख्य सहायक पूरा क्षेत्र करता है' },
    { title: 'जाँच', detail: 'श्लोक, स्रोत और कठोर आलोचना, तीनों अलग-अलग' },
    { title: 'सुधार', detail: 'कमियाँ ठीक करना और दुर्बल भाग गहरा करना' },
    { title: 'दोबारा जाँच', detail: 'सुधार सचमुच हुए या नहीं' },
  ],
}

const S = '/tmp/claude-0/s/785700075280/scratchpad'
const R = '/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
const { n, folder, name, extra } = args
const F = `${R}/${folder}`
const NOTES = `${S}/notes/${folder}`

const LAW = `You work on field ${n}, "${name}", of a research project on ancient Indian science. Before anything else read these files completely, in this order, with the Read tool: ${R}/PROMPT.md (all 190 lines, the owner's rules, they override everything here), ${R}/methodology.md, ${R}/NEXT.md, section 1 and the section of field ${n} in ${R}/PLAN.md, and ${S}/AGENT_GUIDE.md (tools, evidence rules, file formats, ids). S in the guide means ${S}, R means ${R}. You are a "सहायक": work only on this field, start no other agents, do not push to git.`

const LEAD = {
  type: 'object',
  required: ['complete', 'sources_full', 'sources_partial', 'hypotheses_total', 'hypotheses_new', 'cases_ka', 'cases_kha', 'myths', 'weakest', 'not_done'],
  properties: {
    complete: { type: 'boolean', description: 'true only if every file of the field exists and the audit shows no open problem' },
    sources_full: { type: 'integer' }, sources_partial: { type: 'integer' },
    hypotheses_total: { type: 'integer' }, hypotheses_new: { type: 'integer', description: 'hypotheses that are not in the example lists of PROMPT.md' },
    cases_ka: { type: 'array', items: { type: 'object', required: ['id', 'title', 'priority', 'transmission', 'confidence', 'line'], properties: { id: { type: 'string' }, title: { type: 'string' }, priority: { type: 'string' }, transmission: { type: 'string' }, confidence: { type: 'string' }, line: { type: 'string', description: 'the finding in one plain Hindi sentence' } } } },
    cases_kha: { type: 'array', items: { type: 'object', required: ['id', 'title', 'match', 'line'], properties: { id: { type: 'string' }, title: { type: 'string' }, match: { type: 'string' }, line: { type: 'string' } } } },
    myths: { type: 'array', items: { type: 'string' } },
    weakest: { type: 'array', items: { type: 'string' }, description: 'the weakest points, honestly' },
    not_done: { type: 'array', items: { type: 'string' } },
  },
}

const FINDINGS = {
  type: 'object',
  required: ['checked', 'findings', 'overall'],
  properties: {
    checked: { type: 'string', description: 'exactly what was opened and compared, with counts' },
    overall: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        required: ['severity', 'where', 'problem', 'evidence', 'fix'],
        properties: {
          severity: { enum: ['critical', 'major', 'minor'], description: 'critical: false or invented verse, number, date, quote, source or verdict; major: verdict not supported by the frozen criteria, missing counter-evidence, wrong citation, a rule of PROMPT.md not met; minor: the rest' },
          where: { type: 'string', description: 'file and id' },
          problem: { type: 'string' },
          evidence: { type: 'string', description: 'what the opened source really says, with file and page or line' },
          fix: { type: 'string' },
        },
      },
    },
  },
}

const leadPrompt = `${LAW}

Then read your brief ${S}/briefs/${folder}.md.

You are the main researcher and the whole field is yours. If files in ${NOTES} or in ${F} already hold work on this field, an earlier helper was interrupted: read ${NOTES}/00-STATE.md and ${NOTES}/00-HANDOVER.md first if they exist, continue from there, do not start again and do not throw work away. Follow section 11 of the guide from the first hour on (state file, finished cases straight into ${F}/report.md and the tables), because the machine can restart at any moment.

Work in the order of section 5 of the guide: brainstorm, write hypotheses with criteria, run ${S}/tools/prereg.sh ${n}, only then read evidence. Read at least 25 sources in full (PROMPT.md demands 20 as the minimum) and write a note for each one straight away into ${NOTES}. Work out every धारा क case with all the parts listed in section 7 of the guide. धारा क matters most: give it most of your time and depth. Go beyond the well-known lists, the owner wants new connections that are honestly tested, including the ones that fail.

Quality bar, in this order: nothing invented, nothing exaggerated, both sides argued at full strength, the original text actually read in its context with commentaries, the transmission route shown link by link or plainly said to be missing, and plain Hindi that a non-scientist can follow. A smaller number of cases worked out properly is better than many thin ones, but do not stop at the minimum while strong leads are still open.

${extra || ''}

Before you finish: run "python3 ${S}/tools/tables.py audit ${n}", "${S}/venv/bin/python -I ${S}/tools/skt.py verify" on ${F}/shlokas.csv and on ${F}/claims.csv (--col 'मूल संस्कृत'), and "python3 ${S}/tools/tables.py lint" on all reports, and repair what they show. Then return the structured summary. Say honestly what is weak or not done.`

phase('शोध')
let lead = await agent(leadPrompt, { label: `शोध: ${name}`, phase: 'शोध', schema: LEAD })
for (let turn = 2; turn <= 4 && (!lead || !lead.complete); turn++) {
  log(lead ? `मुख्य सहायक ने कुछ काम अधूरा बताया, आगे का सहायक (${turn}) उसे पूरा कर रहा है` : `मुख्य सहायक बीच में रुका, आगे का सहायक (${turn}) वहीं से काम उठा रहा है`)
  const cont = await agent(`${leadPrompt}

IMPORTANT: this is turn ${turn}. An earlier helper has already done part of this field. ${lead ? 'Its own summary: ' + JSON.stringify(lead) : 'It stopped without a summary.'} Read its state file, notes and files first, finish what is missing, and keep the pre-registered criteria unchanged.`, { label: `शोध (आगे ${turn}): ${name}`, phase: 'शोध', schema: LEAD })
  lead = cont || lead
}
if (!lead) return { error: 'the research stage returned nothing' }
log(`शोध पूरा: ${lead.sources_full} स्रोत पूरे पढ़े, धारा क के ${lead.cases_ka.length} मामले, धारा ख के ${lead.cases_kha.length} मामले`)

phase('जाँच')
const CHECK = `${LAW}

You did not write this field, another helper did. Your task is to find what is wrong in it. Do not edit any file. Report only what you have checked by opening the text yourself, and give for each finding the place, the evidence and the fix. If something is right, do not report it. An empty list is an honest result only if you really checked everything asked.`

const checks = (await parallel([
  () => agent(`${CHECK}

Your lens: VERSES AND TEXTS. Check every row of ${F}/shlokas.csv, every verse in ${F}/claims.csv and in the rows ख-${n}.* of ${R}/prior-knowledge/cases.csv, and every verse printed in ${F}/report.md.
1. Run the verify command of skt.py on the tables, then look up by hand all that are CHECK or NONE. For the others read the found place too: is it the right text, the right chapter and verse number, the whole verse, letter for letter, with no editor's marks left?
2. Read the verses before and after and the commentary where one is available. Does the literal meaning given in the report hold? Is a modern idea read into it? Are there really two translations, and do the named translators say that? Open them.
3. Are the composition dates and manuscript dates backed by an opened source? Are later additions and different numberings mentioned?
4. Any verse that is in no opened source must carry "अपुष्ट उद्धरण".`, { label: 'जाँच: श्लोक', phase: 'जाँच', schema: FINDINGS }),
  () => agent(`${CHECK}

Your lens: SOURCES AND FACTS. Go through ${F}/sources.md, ${R}/uncredited/cases.csv (rows क-${n}.*), ${R}/prior-knowledge/cases.csv (rows ख-${n}.*) and ${F}/report.md.
1. Open every source marked "पूरा पढ़ा" or "अंश पढ़ा" (local copies are in ${S}/lib, otherwise fetch them). Is the quoted sentence there, at that page? Does the source really support the sentence of the report that cites it? Is a claim credited to a source that only repeats another one?
2. Check author, title, journal, year and DOI (use the doi command). Check every date, number and name in the case tables against an opened source. Check what the report says a textbook teaches against the opened textbook.
3. Is "पूरा पढ़ा" believable: is there a note file in ${NOTES} and is the text complete? Count honestly how many sources were read in full. Fewer than 20 is a critical finding.
4. Look for circular proof (two proofs that go back to one), for facts without any source id, and for search summaries used as evidence.`, { label: 'जाँच: स्रोत', phase: 'जाँच', schema: FINDINGS }),
  () => agent(`${CHECK}

Your lens: HOSTILE REVIEWER. Read ${F}/report.md, the section of field ${n} in ${R}/uncredited/report.md and ${R}/prior-knowledge/report.md, all tables, myths.md, open-questions.md and review.md as the harshest fair-minded expert in the history of science would, one who distrusts national pride and European pride equally.
1. For every verdict: does the evidence meet the criteria that were frozen before the search (columns सिद्ध करने की कसौटी, असिद्ध करने की कसौटी) and the table in PLAN.md section 1? Is priority used as proof of transmission? Is a statement presented as a calculation, or a calculation as practice?
2. Search actively for counter-evidence the author missed: earlier Greek, Babylonian, Chinese or Islamic parallels, critics' articles, later dates of texts, interpolated verses. Use the tools and open what you find.
3. Is the strongest opposing argument stated fairly and with a name? Is anything exaggerated, or belittled? Are independent discovery, coincidence, mistranslation and late addition really weighed?
4. Which important or promising case is missing or treated too thinly? Which hypotheses were left untested although sources are at hand?
5. Go through PROMPT.md sections 3 to 11 one by one: what is not met? Is the Hindi plain, are hard words explained, is the summary on top understandable alone?`, { label: 'जाँच: आलोचक', phase: 'जाँच', schema: FINDINGS }),
])).filter(Boolean)

const all = checks.flatMap((c, i) => c.findings.map((f, j) => ({ no: `${i + 1}.${j + 1}`, ...f })))
const count = s => all.filter(f => f.severity === s).length
log(`जाँच में मिला: ${count('critical')} गंभीर, ${count('major')} बड़ी, ${count('minor')} छोटी कमियाँ (${checks.length} में से 3 जाँचकर्ता)`)

const REPAIR = {
  type: 'object',
  required: ['fixed', 'rejected', 'deepened', 'sources_full_now', 'still_open'],
  properties: {
    fixed: { type: 'array', items: { type: 'string' }, description: 'finding number and what was changed' },
    rejected: { type: 'array', items: { type: 'string' }, description: 'finding number and the evidence why the finding is wrong' },
    deepened: { type: 'array', items: { type: 'string' }, description: 'cases or hypotheses worked out further, with new source ids' },
    sources_full_now: { type: 'integer' },
    still_open: { type: 'array', items: { type: 'string' } },
  },
}

phase('सुधार')
const repair = await agent(`${LAW}

Read also the brief ${S}/briefs/${folder}.md and the notes in ${NOTES}. The main researcher of this field has finished, and three independent checkers have examined the work. You now repair it and make it deeper.

Part 1, repair. Below are all findings. Take every one, open the evidence yourself, and decide. If the finding is right, correct the files at every place where the error appears (field report, shared reports, tables, sources). If a verdict was too strong, lower it. If the finding is wrong, keep the text and record why. Do not change the frozen hypothesis texts and criteria.

Part 2, depth. Choose the weakest or thinnest important धारा क cases and at least five hypotheses that are still "जाँच बाकी" or that the reviewer called promising. Work them out with new sources that you open and read in full, with the same care for the opposing side, and add them to the tables and the reports. Results that fail are as welcome as results that hold.

Part 3, record. Add to ${F}/review.md a table "स्वतंत्र जाँच में मिली कमियाँ और उनका सुधार" (कमी, क्या किया, क्यों). Keep the summary at the top of ${F}/report.md in step with the new state. Run the audit, verify and lint commands of the guide and repair what they show.

Main researcher's summary: ${JSON.stringify(lead)}

Findings: ${JSON.stringify(all)}`, { label: 'सुधार और गहराई', phase: 'सुधार', schema: REPAIR })
if (repair) log(`सुधार: ${repair.fixed.length} ठीक, ${repair.rejected.length} कारण सहित अस्वीकार, ${repair.deepened.length} भाग गहरे किए`)

phase('दोबारा जाँच')
const heavy = all.filter(f => f.severity !== 'minor')
const recheck = await agent(`${CHECK}

This is the second check, after repair. 
1. For each finding below, open the files and the evidence and see whether it is truly settled. If the repairer rejected it, judge whether the reason holds.
2. The repairer added new material (see its report). Check it as strictly as new work: verses, quotes, dates, verdicts against the criteria, opposing side.
3. Pick at random eight verses and eight sources of the whole field, not those named in the findings, and compare them with the originals.
4. Run "python3 ${S}/tools/tables.py audit ${n}". Read the summary on top of ${F}/report.md once more as a reader who knows nothing of the subject: is it clear, and does it match the details below it?
Report only what is still wrong.

Repair report: ${JSON.stringify(repair)}

Earlier findings: ${JSON.stringify(heavy)}`, { label: 'दोबारा जाँच', phase: 'दोबारा जाँच', schema: FINDINGS })

let last = null
if (recheck && recheck.findings.length) {
  log(`दोबारा जाँच में ${recheck.findings.length} बातें बाकी मिलीं, अंतिम सुधार हो रहा है`)
  last = await agent(`${LAW}

A second check of field ${n} found the points below still wrong. Open the evidence for each, correct every place where the error appears, or record in ${F}/review.md with evidence why the point is not an error. Do not change the frozen hypothesis texts and criteria. If a point cannot be settled with the sources at hand, lower the verdict and put the question into ${F}/open-questions.md. At the end run the audit, verify and lint commands of the guide and repair what they show.

Points: ${JSON.stringify(recheck.findings)}`, { label: 'अंतिम सुधार', phase: 'दोबारा जाँच', schema: REPAIR })
}

return { lead, checks: checks.map(c => ({ checked: c.checked, overall: c.overall, n: c.findings.length })), findings: all.length, repair, recheck, last }
