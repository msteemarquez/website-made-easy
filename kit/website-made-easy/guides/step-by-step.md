# Website Made Easy: step-by-step checklist

From your download link to a launched client website: 49 steps in 7 parts. The same list with tick boxes that remember your progress is in `guides/step-by-step.html`.

## Part 1. Download and set up

_Once, about 20 minutes._

- [ ] **1. Open your download link.** Open the link from your purchase email and tap **Download the kit**. The link works **one time**, so let the download finish before closing the page.
- [ ] **2. Keep the zip safe.** Save `website-made-easy.zip` somewhere you'll find it, and keep a copy as a backup (for example in iCloud Drive, Google Drive or Dropbox).
- [ ] **3. Unzip it.** Double-click the zip. You get a folder called **website-made-easy**.
- [ ] **4. Move the folder to Documents.** Drag **website-made-easy** into your Documents folder. This is your workspace for every client from now on.
- [ ] **5. Get Claude.** Go to claude.ai/download and install the **Claude desktop app** (or Claude Code in the terminal). You need a Claude plan that includes Claude Code.
- [ ] **6. Sign in.** Open the app and sign in to your Claude account.
- [ ] **7. Open the kit in Claude.** In the desktop app, open the **Code** tab and choose the **website-made-easy** folder. (Terminal: go into the folder and type `claude`.)
- [ ] **8. Check Claude can see the kit.** Type: `What's in this kit?` Claude should describe the menus, intake, guides, library and clients.

## Part 2. Learn the kit

_About 30 minutes. Do this before your first client._

- [ ] **9. Read START HERE.** Open `START HERE.md` in the kit folder.
- [ ] **10. Look at the example site.** Double-click `clients/example-morgan-hale/site/index.html`. Scroll slowly to see the motion.
- [ ] **11. Explore the motion menu.** Open `menus/motion-menu.html`. Turn on **Slow motion** and note the numbers of effects you like (M01 to M37).
- [ ] **12. Learn the parts of a website.** Open `menus/website-anatomy.html` and tap each part. Use these names with clients and Claude.
- [ ] **13. Read the premium standard.** Open `library/premium-standard.md`. It's what every site must pass, and what Claude checks before showing you anything.
- [ ] **14. See a finished intake.** Open `intake/client-intake.html#sample` to see the bakery's answers in the questionnaire.
- [ ] **15. Practise with the bakery.** Tell Claude: `Build the website for sample-bayside-bakery`. Watch it plan, build and run the Premium review. Then try a change: `Make the hero headline shorter.`
- [ ] **16. Skim the guides.** `guides/trust-builders.md`, `guides/industry-playbooks.md` and `guides/freelancer-process.md`. You'll use them on every project.

## Part 3. Win and start a client

_For each new client._

- [ ] **17. Hold the discovery call.** 20 to 30 minutes. Ask the questions in `guides/freelancer-process.md`: the one thing the site should do, their best customer, their customers' worries, sites they like, deadline.
- [ ] **18. Agree the project in writing.** What's included (pages, rounds of changes, who writes the words, who provides photos), timeline, price and deposit. The client owns their domain and hosting.
- [ ] **19. Create the client folder.** Tell Claude: `New client: <business name>`. A folder appears in `clients/`.
- [ ] **20. Send the questionnaire.** Email `intake/client-intake.html` to your client, or fill it in together on a call. They tap **Download answers** and send you the file.
- [ ] **21. File the answers.** Put the `intake-answers-….md` file into the client's folder.
- [ ] **22. Collect the brand.** Logo into `brand/logo/`, photos into `brand/photos/` (only photos they own), and any brand notes into `brand/brand.md`.
- [ ] **23. Collect sites they like.** Links and what they like about each in `references/references.md`; screenshots into `references/screenshots/`.

## Part 4. Plan and build

_Usually one sitting._

- [ ] **24. Ask for the plan.** Tell Claude: `Plan the website for <client>`. You get the art direction, pages, sections in order, motion picks, trust builders and how the customers' goals shape the words.
- [ ] **25. Approve or adjust the plan.** Change anything you like ("use the salon playbook", "add M29 for the gallery"), then send the plan to your client to approve.
- [ ] **26. Build it.** Tell Claude: `Build the website for <client>`.
- [ ] **27. Check the Premium review.** Claude scores the site on 12 checks and fixes anything below perfect. Ask `Premium review <client>` any time to see the scores.
- [ ] **28. Look at it yourself.** Double-click `clients/<client>/site/index.html`. Scroll the whole page on your computer, then make the window narrow to see the phone layout.
- [ ] **29. List what's still needed.** Claude tells you which real photos, reviews, numbers or license details are missing. Ask your client for them.

## Part 5. Review with your client

_Two rounds of changes is a good standard._

- [ ] **30. Option A: show it on a video call.** Open `clients/<client>/site/index.html` in Chrome or Safari, then start your Zoom or Google Meet call and choose **Share screen** → that browser window. Scroll slowly so the client sees the motion. To show the phone version, make the window narrow, or open it on your phone and share that screen.
- [ ] **31. Option B: send a preview link.** Tell Claude: `Prepare a preview of <client>'s site`. It adds a hidden "don't show on Google" tag to every page. Then upload the `site` folder the same way as the "Create the account" and "Upload the site folder" steps in Part 6 (Cloudflare, name it for example `bayside-preview`) and send the client the pages.dev address. Anyone with the link can open it, but it isn't listed anywhere and search engines skip it.
- [ ] **32. Collect feedback on the preview.** Ask the client to send all their changes in one message, using the part names from the anatomy guide ("hero", "FAQ", "footer").
- [ ] **33. Make the changes.** Paste the list to Claude: `Here's my client's feedback: …`. Refresh the page to check each one.
- [ ] **34. Second round, then sign-off.** Repeat once more if needed, then get the client's written OK to launch.
- [ ] **35. Run the final checklist.** Tell Claude: `Run the final checklist for <client>`. It runs the Premium review and the design checklist and fixes what it can.

## Part 6. Launch

_About 15 minutes, plus waiting time for a domain._

- [ ] **36. Open the Cloudflare guide.** Open `guides/host-on-cloudflare.html`. It has its own tick boxes for every click.
- [ ] **37. Create the account in the client's name.** Sign up at dash.cloudflare.com with the client (or have them add you as a member).
- [ ] **38. Remove the preview tag.** If you made a preview, tell Claude: `Get <client>'s site ready for launch`. It removes the "don't show on Google" tag so the real site can be found.
- [ ] **39. Upload the site folder.** Workers & Pages → Create application → Drag and drop your files → name it → drag in `clients/<client>/site` → Deploy site.
- [ ] **40. Check the live site.** Open the pages.dev address on a phone and a computer. Test every button, link and the form.
- [ ] **41. Connect the domain.** Project → Custom domains → Set up a domain. Add both `name.com` and `www.name.com`. Follow the guide for where the domain was bought.
- [ ] **42. Set up the contact form.** Netlify Forms or Formspree (see `PUBLISH.md`), or keep phone, email and booking links. Send a test message.
- [ ] **43. Final look on the real address.** Padlock showing, photos loading, menu working on a phone, no example text anywhere.

## Part 7. Hand over and grow

_Finish well and earn more from each client._

- [ ] **44. Send the handover note.** Use the note in `guides/freelancer-process.md`: the address, where the domain and hosting live (in the client's name), where enquiries go, how to ask for changes.
- [ ] **45. Collect the final payment.** As agreed in Part 3.
- [ ] **46. Ask for a review and permission to show it.** A short testimonial for your own website, and permission to show the site in your portfolio.
- [ ] **47. Offer a care plan.** Monthly updates, new photos or listings, seasonal refreshes, extra pages.
- [ ] **48. Back up the client folder.** Copy `clients/<client>` to your cloud drive. It holds everything needed to update the site later.
- [ ] **49. Next client.** Back to Part 3. Each one gets faster.
