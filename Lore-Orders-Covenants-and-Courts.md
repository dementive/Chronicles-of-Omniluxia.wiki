# Orders, Covenants, and Courts

<!-- painting:start -->
<figure class="painting"><img src="https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets/art/mount-balthazar.jpg" alt="One of the ways beneath Mount Balthazar. The ewes that stray inside do not come back out."><figcaption>One of the ways beneath Mount Balthazar. The ewes that stray inside do not come back out.</figcaption></figure>
<!-- painting:end -->

*[Lore Updates](Lore-Updates) · [Order of Yvius Balthazar](Order-of-Yvius-Balthazar) · [Yedidyhan](Yedidyhan) · [Shannahs Court](Shannahs-Court) · [Pastoral Council](Pastoral-Council) · [Helluvianism](Helluvianism)*

## omni balthazarian endgame

*Mod source `localization/english/missions/omni_balthazarian_endgame_l_english.yml`*

### Fort of the Beacon Line

The watch knows which fire calls for relief. Provisions are kept inside the walls so that a garrison can hold while the next station answers.

### The Sword Master's Signal Orders

The captains know which orders to obey when the fires go up, and the companies have drilled together under the Sword seal.

### The Wardens' Signal Orders

The wardens can send the nearest companies as soon as a signal is confirmed, and dispatch riders carry word ahead to clear the roads.

### Every Brother Must Choose

The chapter has heard the warrants, and the captains know the seals may part. Call the brothers one at a time and ask whose orders they will answer. The clerk can close the roll once three have sworn before the Faith seal.

### The Beacons Of The Borderland

A warning from Ridkiath takes a day to reach Balthazaria by horse in good weather. The wardens have marked hills from which they can pass a fire signal all the way to the chapter. Fortify both ends of the line, fill their provincial stores, and keep enough men in reserve to answer a call. If either province runs short of space, its cities can build granaries. Once the line is tested, decide whose order will bring the companies out.

### Where Both Masters Fell

Both masters fell at Kiaguthmajnnorr in 996 LC. If we, a subject, or an ally hold the field, carry the roll of the dead there and restore the cairn. If we have no passage when the task finishes, read the names at Balthazaria.

### Call to Chapter

Ask this brother to swear before the Faith seal. The gold cost scales with realm rank. Loyal brothers and frontier brothers are more likely to swear; a refusal strengthens the Sword Master.

### Call the Omostthanat

Ask the Shannah to proclaim the Order's war against the Deep Host a sacred cause. The Swords of Hellas will march north. Costs 40 Favor.

### Bargain with Lanuthua

The chained thing below Nimzur knows where the host will come up. It has asked for a window facing north.

### Call Herue's Levies

The king beneath our seal owes the watch his levies. Pay their marching wages and call them in.

### The Faith Master at Ddu-Nuinop

The Faith Master is away at the Apostolic Palace, and the second seal sits in the chapter strongbox.

### Sworn Before the Faith Seal

This brother has sworn before the chapter to stand with the Faith seal if the Order divides.

### The Banners Furled

Both banners hang in the chapter hall again. The widows of the winter war receive the same pension as the widows of Kiaguthmajnnorr.

### Deserters on the Ice

Men who accepted the amnesty are walking home across the frozen fords.

### The Legate's Seal

A legate of the Shannah sits in the chapter with a third seal. He signs nothing, but both masters know he is reading.

### Lanuthua's Road

The captains know where the host will come up, because the thing below Nimzur told them.

### The Masters' Cairn

Both seals of the Order are set in the stones above the masters who fell here.

### A Letter from Ddu-Nuinop

The courier from Ddu-Nuinop has ridden through three changes of horses, and he will not surrender his satchel until the Faith Master, <code>[ROOT.GetCountry.GetRuler.GetName|Y]</code>, comes down to the gate in person. The seal belongs to the Shannah, <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_charter_shannah').GetCharacter.GetName|Y]</code>, and the summons beneath it names <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> alone. It says nothing of the chapter, and nothing of the Sword Master. The last master of the Order called to the Apostolic Palace went to answer for the hospices, and the clerks remember that he came home with a lighter purse and a longer list of obligations.

<code>[ROOT.GetCountry.GetCoRuler.GetName|Y]</code> reads the letter twice before handing it back. 'Go, by all means. Somebody must keep the watch while the Faith goes visiting.' The stewards want the Faith Master to travel with a proper retinue, gifts for the Palace, and a fair copy of the accounts, because the See remembers who arrives empty-handed. The captains would sooner see the second seal locked in the chapter strongbox, where both masters can see it, and the journey made quickly by a pilgrim with nothing to sign.

### Beneath the Apostolic Palace

The audience hall is colder than the chapter house at Balthazaria, although the braziers burn all day and the floor has been swept twice since dawn. <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> waits among petitioners from the southern sees until a deacon calls the name of the Order, and by the time the Faith Master reaches the dais the Shannah already holds a copy of the roll of the dead from Kiaguthmajnnorr.

'Your brothers send me receipts instead of hymns,' the Shannah says, 'and I am told the receipts are honest. Tell me how the Order fares, Faith Master.' <code>[ROOT.GetCountry.Custom('ob_summons_inquiry')]</code> <code>[ROOT.GetCountry.Custom('ob_summons_host')]</code> <code>[ROOT.GetCountry.Custom('ob_summons_lanuthua')]</code> The chamberlain's pen has stopped moving, and the petitioners behind the rail have gone quiet enough to hear the answer.

### The Chamberlain's Ledger

On the last evening before the charter is read, the Palace chamberlain asks <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> to walk with him through the archive. He stops at a shelf of northern correspondence, draws out three letters bound with a cord, and lays them open beneath the lamp. The hand belongs to a frontier clerk, but the seal at the foot of each page is the Sword seal, and every letter asks the See to recognize one master over the brotherhood.

'His Holiness has not answered them,' the chamberlain says, 'and he would prefer not to. Brothers who write to Ddu-Nuinop about one another usually end by writing about a war.' A rebuke from the Palace would reach every chapel in the north before the snows, although the See will expect gratitude in proportion. The letters could also go into the brazier tonight, with no one at Balthazaria the wiser. Or <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> could ask the Shannah to bless a single seal, held by the hand now resting on the ledger.

### The Chapter Hears the Charter

The bells of Balthazaria ring the Faith Master through the gate half a year after the courier first rode in. The road north was slower than the road south, because every chapel along the way wanted to hear what the Palace had said, and <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> told each of them a little less than the one before.

The chapter strongbox is waiting in the hall with the clerks beside it. <code>[ROOT.GetCountry.Custom('ob_sword_absence')]</code>

### Sworn Before the Seal

<code>[SCOPE.sChar('ob_called').GetName|Y]</code> comes to the chapter hall at the hour appointed and kneels on the same stone where the founders took their oaths. The clerk reads the words slowly, because the brother has asked him to, and when they are finished <code>[SCOPE.sChar('ob_called').GetFirstName]</code> lays a hand on the Faith seal and repeats them without looking at the page.

The witnesses sign their names below his. If the chapter divides, this brother has already said where he will stand.

### An Empty Chair

The chair set out for <code>[SCOPE.sChar('ob_called').GetName|Y]</code> is still empty when the bell for the third hour stops ringing. A boy arrives at last with a note. The brother sends his respects, and regrets that duties on the frontier keep him from the chapter.

The duties in question were assigned by the Sword Master the evening before. By supper the captains know that a brother was called and did not come, and several of them are drinking to his health.

### The Chapter Has Been Called

The clerk lays the roll beside the warrants from the hospice hearing. A man who has signed will have his name read aloud if either master calls the companies out under a separate seal. <code>[ROOT.GetCountry.Custom('ob_chapter_lean')]</code>

The clerk asks for leave to close the book and put it with the muster rolls. Both masters know what they will find there when the next order is read.

### The Beacons of the Borderland

At dusk a fire goes up above Ridkiath. The keeper at the next station covers his lamp and opens it twice, and the answer travels down the hills to Balthazaria before the horses have been saddled. The wardens know the line works. They have asked for written orders about who can call out the reserve when the signal is real.

The Sword Master wants the captains to answer to him so he can send the companies on a single command. The wardens ask to keep the signal codes themselves. Their proposal lets the nearest company march as soon as a warning is confirmed, while runners bring word to the chapter.

### The Legate Rules

The legate arrives with two deacons and no soldiers, and he asks for the chapter hall to be cleared of everyone who carries a sword. It takes the captains most of a morning to decide whether to obey. When they do, the legate reads the ordinance aloud, then the letters from the Palace archive, and then the Shannah's judgment, which is shorter than either.

<code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code> will go south to do penance at Ddu-Nuinop, and his household companies will go with him. A brother who has sworn before the Faith seal takes the Sword seat that evening. Nobody in the hall raises a hand against the decision, although several of the departing captains stop at the door to look back at it.

### The Legate Is Refused

The legate reads the Shannah's judgment from the chapter steps because the rival captains will not let him into the hall. When he reaches the end, <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code>'s heralds answer that the See has no seat in the chapter and never has, and by nightfall the frontier companies have left the town with their banners uncased.

The legate does not wait for the fighting. Before he rides south he nails a second letter to the chapel door, and by the end of the week every priest in the north is reading it aloud. The rival chapter is outside the communion of Hellas, and so is anyone who marches under its banner.

### The Banners Change Hands

The war between the chapters is over, and the seal of the old Order hangs from the belt of the man who demanded it. The clerks who kept the chapter book at Balthazaria have carried it to the new master's camp, because the rolls of the dead and the warrants of the hospice belong to the brotherhood and not to either banner.

<code>[ROOT.GetCountry.GetRuler.GetName|Y]</code> orders the book opened to the last entry and reads it aloud. The watch still needs its towers, Herue still needs its peace, and the drow are still under the mountain. Whoever holds the seal now holds those obligations with it.

### Brothers on the Ice

The ford below the borderland forts has frozen hard enough to carry a horse, and on the third morning a rider from the rival camp walks his mount halfway across and waits. He has come to ask for the bodies of two brothers killed in a skirmish the week before. He also asks, more quietly, what the Faith seal would offer a man who came home.

The captains on our bank are divided. An amnesty paid in coin would empty more tents in the rival camp than a battle, and many of the men across the ice are cousins of the men holding the ford. Some of our own officers would rather take the envoy prisoner and remind the frontier which chapter keeps its prisoners.

### The Hospice Opens to Both

The hospice steward, the same man who once stood before the chapter with an empty grain sack, has opened his doors to the wounded of both banners. His sisters lay men from the frontier companies beside men from the chapter guard, and when the captains complain he shows them the exemption that keeps the hospice under the Faith seal.

What the steward does with that exemption depends on what the chapter decided when the warrants were heard. Men remember who fed their brothers in the hard winter, and some of them will remember it when they are well enough to choose a camp.

### The Prisoner Below Nimzur

The gaoler at Nimzur sends word that the prisoner has asked to see you. When you come down to the chapel, Lanuthua is standing at the end of his chain with frost on his collar. He has heard the bells ring for a muster and then go quiet, and he knows what it means when a brotherhood rings for war and no one rides north.

'Your towers are going dark,' he says. 'The ones below the mountain can count them as well as I can. I know the road they will take when they come, and I know where it comes up.' He wants nothing for it but a window facing north. The brothers on guard would sooner brick up the chapel and leave him to the ice.

### The Letters Read Aloud

A brother who used to copy accounts for the hospice slips into the rival camp with a list of names, and on the next feast day he stands up at the camp chapel and reads them. They are the names from the letters in the Palace archive, the captains who asked Ddu-Nuinop to give one master the whole brotherhood while promising the chapter they wanted nothing of the kind.

Some of the men in that chapel had marched because they believed the Sword seal was defending the old covenant. By morning two of their officers have ridden across to our lines with their companies' muster rolls.

### The Watchfires Go Out

The tower above Nordmajnng has been dark for eleven nights. Its garrison marched south to answer a muster, though nobody at the post can say which master's muster it was, and the shepherds who used to bring the watch their milk have started driving their flocks down from the high pastures early. Another tower in the borderland has gone dark since, and the reports that should reach the chapter from the passes now arrive at whichever camp is nearer.

The brothers on both sides of this war swore the same oath to the same frontier. While they hold the fords against one another, the roads beneath Mount Balthazar go unwatched, and the Drow have always been patient listeners. The quartermaster asks for an order to relight the towers. Both camps have told him the men will come back when the war is over.

### The Ice Opens

The watch at Mount Balthazar sends its warning in the third hour of the night. By dawn the wardens have woken the chapter house and unsealed the stores. Scouts report that the Drow have taken the lower road.

The captains have put the watch roll beside their map. They ask the chapter to send to any courts that owe us men before the road closes. <code>[ROOT.GetCountry.Custom('ob_lanuthua_offer')]</code>

### The Ice Closes

The last drow company has gone back down the road it came up, or into the snow beside it, and the brothers who held the cave mouth are being relieved for the first time since the fires were lit. The chapter surgeons are still counting. The quartermasters have started to count too, because the stores that were filled before the alarm are nearly empty.

<code>[ROOT.GetCountry.Custom('ob_deep_host_outcome')]</code>

### The Road Beneath Is Empty

The watch at the cave mouth has kept the fires lit for a season, and the road beneath the mountain is still empty. Scouts who went down as far as the deeper Drow storehouses found the doors torn off and only the bones of pack animals within.

Whatever power gathered below has gone elsewhere or broken apart. The captains are not sure whether to be relieved, and most of them have asked to keep the watch anyway.

### The Bells of Balthazaria

<code>[ROOT.GetCountry.Custom('ob_deep_host_homecoming')]</code>

By the gate a brother waits with the roll of Kiaguthmajnnorr tucked inside his coat. He was the rider who brought word that both masters had fallen. It took him three days to get home, and by then the families had gathered at the gate to ask which of their sons were coming down the road behind him.

He asks for leave to go back to the cairn. The heralds can ride ahead, and if a lord bars the way, they can lay the Order's claim to the field before him. The brother has only one thing to add. 'Let me bring them better news this time.'

### The Swords of Hellas

The proclamation reaches Balthazaria ahead of the soldiers who march behind it. The Shannah has declared the Order's war against the Deep Host an Omostthanat, and from the balcony of the Apostolic Palace every Helluvian realm has been told whose watchfires are burning in the north.

The Swords of Hellas arrive a fortnight later with their own chaplains and their own supply carts. Their captain brings his muster roll to the chapter and asks where his men will be most useful, and makes it plain that he will be going home as soon as the host is broken.

### A Window Facing North

The masons cut the window in a single night, and Lanuthua stands at it until dawn with the frost thickening on his chains. Then he talks. He names the cave where the host will come up, the hour it will move, and the gallery where its commander keeps her stores, and the clerk writes it all down while the brothers on guard keep their hands on their swords.

In the morning the cell is empty. The chains lie on the floor in a frozen ring, and the window is too narrow for a cat. The gaoler swears he never closed his eyes.

### Where Both Masters Fell

The brothers find the cairn at Kiaguthmajnnorr by the stones that have fallen from it. The banner they wedged between the top courses has rotted, but a strip of its binding remains and the symbol of the <code>[ROOT.GetCountry.GetName|T]</code> can clearly be seen. Now that the place has been confirmed beyond a doubt, the soldiers worked together to rebuild the shrine without speaking, completing the sacred rituals of the Order and purifying the site in holy silence.

<code>[ROOT.GetCountry.Custom('ob_cairn_seals')]</code> The clerk has brought the same roll the widows asked to see during the inquiry. He will read every name before the chapter closes the mortar over its mark.

### Iron For The Watch

The new Winter Watch is drawing spears from the old armory. They have been mended so often the smiths refuse to put their mark on them. Bring iron into the chapter towns, by the caravans from the south or from mines of our own, and set the smiths to work beside a training ground. What they make can go to the watch, or to the Herulian merchants who have offered to buy it.

### The Watch Armories

Every company of the watch draws its spears and mail from the chapter forges.

### Iron for the Watch

The first ingots come up the road to the chapter towns on a frosty morning, and by nightfall the smiths have lit their forges to fill the Winter Watch's first orders. The quartermaster has the old armory rolls open on his bench. Half the spears listed there are broken, and the mail is so patched that most of it is held together by the patches.

The captains are lining up the men who need new spearheads, while the market keepers have offered to buy the first bars the smiths can spare. They say the merchants in Herue often pay more, if a buyer there can send silver, though they will take the iron on their own account if the road closes or the money fails to come.

## omni balthazarian order

*Mod source `localization/english/missions/omni_balthazarian_order_l_english.yml`*

### Escorted Merchant Convoys

Merchants load their own cargo beside the chapter's supplies. The escorts sail on published dates, so the harbormasters know when to have a berth ready.

### The Winter Grain Fleet

The chapter has reserved convoy space for grain, and the granary keepers can draw on the holds when the roads close.

### Relief of the Northern Forts

Men who have spent winters on the northern walls are taking their turn at home while the reserve keeps the watch.

### Holdings for the Returning Families

The clerks have entered the veterans' households on the capital rolls, and their children have a door to wait behind when the muster bell rings.

### Letters to the Courts of Herue

The envoys carry the chapter's terms to the royal courts. A king who swears fealty can keep his seat and hear the towns' petitions himself.

### Muster Rolls for Herue

The captains have sent in their rolls, and the quartermaster can lay in the companies' pay and provisions before they take the road.

### The Iron Crown's Watch Oath

The king's seal stands beside the chapter's on the northern muster rolls. His wardens have sworn to keep the forts supplied and send men when the watch calls.

### Commissioners of the Chapter

The chapter has sent clerks to open its own courts in the Herulian towns and engineers to survey the walls of those that still bar their gates.

### Grain Reserved for the Hospice

The hospice keeps the grain entered under its exemption. The next levy falls on the estates sworn to feed the watch.

### Bread Before Sermons

A granary and regular grain imports sustain the capital. Full storehouses have done rather more for public contentment than the chapter's sermons.

### The Common Watch

The chapter keeps a full store, a posted watch, and a muster roll that is called every month at this strongpoint.

### The Grain Covenant

Contracts sealed with the merchant houses keep grain moving to the northern markets in every season.

### Bind the Wounds

The chapter has set aside coin and labor to mend the barracks, replace the gear, and pay the arrears owed to the companies.

### The Founding Covenant

The Sword Master commands the watch; the Faith Master administers its revenues, courts, and religious obligations. Extraordinary contributions require both seals, and the chapter hears disputes between the offices.

### The Protector's Command

One Lord Protector now answers for the commands issued in the Order's name.

### Charter of the Northern Sword

The See has written the protection of the northern faithful into its charters, and the watch now stands as a recognized work of the faith.

### Secrets of the Bound Herald

The prisoner names passages the Drow believed forgotten, and every answer he gives ends with a question about our own defenses.

### Wards Beneath the Chapel

Braziers, inscribed chains and an unbroken watch contain the herald. No warden is permitted to hear it alone.

### The Shield Before the Crown

The watch's stores, pay, and reliefs are written against the land itself, so they will outlast the men who wrote them.

### The Last Hearth Lantern

A lamp recovered from the frozen hospice, now kept as a warning to those who stand watch.

### The Counter-Expedition

The brothers are making their way to the Drow storehouses. This shows how long remains before the raid. Keep the capital's grain reserve supplied.

### Balthazarian Order

Founded in 795 LC by Yvius Balthazar among the Astvaenic tribes, this brotherhood of Helluvian knights guards the northern frontier. Its Sword Master commands the companies, appoints their captains, and maintains the watch. Its Faith Master administers the estates, keeps the accounts, and answers for the brotherhood's observance of the faith of Hellas. Neither office grants authority over the other.

Both former masters fell at Kiaguthmajnnorr in 996 LC. Their successors have inherited the same covenant, rather fewer brothers, and a considerable number of unpaid accounts.

### Balthazarian Order

The two seats have been replaced by one Lord Protector, who commands the brotherhood and answers for the defense of the north.

### Gather the Broken Lances

The veterans of Kiaguthmajnnorr come through the gates of <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> with patched shields and families who have lived on borrowed floors for five winters. The clerk has room for every name on the muster roll, but his list of households with a roof to spare is much shorter, and the men have started asking him which of them will be lodged first.

One brother, with frost still in his beard from the road, lays his shield on the table before <code>[ROOT.GetCountry.GetRuler.GetName|T]</code> and asks for a strip of land inside the walls. If the Order calls him out again, he says, his children ought to know where to wait for him. A captain from the frontier has come down with the roster of a garrison that has kept its wall for four winters without relief, and he asks for the returning men to be sent north so that his own can have their turn at home.

The quartermaster can march the veterans to the northern forts, or the clerks can settle the families on holdings near the capital. If the treasury will pay for both, he says, he can relieve the longest-serving garrisons a few at a time while the clerks find land for the rest.

### The Inquiry at Two Empty Seats

Two empty chairs stand beneath the banner brought home from Kiaguthmajnnorr. At the rail of the Court of Law, the families of the dead wait while the clerk reads the names of the masters who fell. The Order held the field that day, but neither the reserve nor the wagons came up when the line began to give.

The Sword Master lays the march order before the clerk. The captains had orders to move before dusk, the Sword Master says, and the stewards still had the grain under lock when the order came. The Faith Master opens the requisition book at the page where those same captains signed for it. Each master asks that their own witnesses be heard first.

### Bread Before Sermons

Families wait outside the Granary in <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> while the quartermaster weighs out the first sacks of the day. Grain has been coming in steadily enough to fill the reserve, and a baker who has bought his flour one sack at a time all winter asks whether he may lay in enough for the week.

The watch has sent down its ration roll with half the entries struck through. The Faith Master asks that the granary feed the households first, since the bakers will raise their prices the moment they hear the walls were given the better sacks. The Sword Master says the men on the walls can keep their full ration without touching the households' grain, if the chapter will pay a merchant for a separate supply.

### Account for the Fallen

The clerk has set the roll of the dead beside the chapter accounts. A woman at the library door asks for the page that lists her sons, and when he finds it, she asks him to find the provisions issued in their company's name as well. He has the receipt. The company signed for a month of bread it never ate.

The Sword Master would send every town its roll and keep the receipts inside the chapter, where the officers who signed them can answer without being shamed in their own districts, since several of them still command companies the Order cannot spare. The Faith Master asks what the towns will make of a verdict they have only heard read aloud, and would send the receipts out with the names, so that each town can see what reached its sons and what the chapter still owes.

### The Table at Balthazaria

The stewards have laid a table for the envoys of Herue in <code>[ROOT.GetCountry.GetCapital.GetName|G]</code>. The invitations went out to every claimant who still holds a hall in the old kingdom, and they asked one plain question: what would it take for the border villages to sow in the spring? Each guest came under the chapter's safe conduct. The stewards have set the toll rolls beside a map of the frontier, so that the rulers can point to the crossings they claim and say who should answer for the riders who use them.

### The Grain Covenant

The first covenant cargo was weighed on the new quay at Balthazaria this morning, and the porters had finished before the carts from the high road came through the gate. A second ship is already standing off the harbor mouth, and the clerk at the capital's granary has opened a fresh page in the shipping book for the factors who have come to sign.

The factors will keep their ships on the northern run through the winter if the chapter stands behind the goods they store on its quays, since few of them can afford to lose a hold of grain to a broken warehouse twice. The quartermaster would rather spend that guarantee on the chapter's own reserve. If the covenant cargoes go straight into the chapter granary, he says, the watch will never have to buy its bread back from the same factors in a hard month.

### The Short Measure

The clerks have spent the season at the new weigh-house in <code>[ROOT.GetCountry.GetCapital.GetName|G]</code>, and every cargo from the house of Vaskarn has come up a tenth short on the chapter's measure. Their factor's bushel has a base two fingers thick, and the last sacks off his ship had a layer of chaff beneath the grain where the porters could not feel it. The house has supplied the covenant since its first sailing, so the shortfall has been eaten in the barracks, in the hospice, and in every tower on the northern wall.

The factor has come to the chapter with a purse already counted out. The captains want his cargo seized and his ships kept out of the Order's harbors, since their men were the ones who stood watch on short bread. The stewards would rather make the house repay what it took and post a chapter weigher on every quay, which would keep the other factors honest without frightening them off. The clerk who kept the tally points out that the factor would pay a good deal more than his purse to keep the matter quiet, and that a merchant who owes the chapter a secret may be worth more than one who has been driven away.

### The Towers Without Relief

The brothers who came back from beneath Mount Balthazar have laid their map beside the watch roll. One of the passages they drew comes out under a tower whose garrison was last relieved before the harvest, and two more surface close enough to the high road that a lookout on the wall might have heard the digging. The captain who drew the map wants every post above that road manned before the Drow can bring wagons up it.

The captains ask to put the veterans on the walls. The men already know the roads, and their families know which seal answers for their pay. The stewards would rather appoint wardens under a commission of the chapter and pay them from a separate account, where the towns can see what the watch costs and no master can borrow from it.

### Where the Darkness Gathers

The clerk from Ridkiath reads out the names of the men who came back, and while he reads, the captain unrolls the map from Mount Balthazar across the chapter table. Soot has blackened half the hide. Where it hides a turning, the brother who drew it puts his finger on the place and tells the chapter what was there, until the masters can follow a road wide enough for carts from the Drow stores almost to the last stair below the watch.

The watch already has its copy, and the captain asks who else should see it. The northern courts have towns of their own above those roads, and a warning under the Order's seal would put them in its debt. The officers who will lead the next company below would rather keep the map among the men who have to use it, since a road the Drow learn we have drawn is a road they will guard.

### The Winter Watch

When the Drow first came down in strength, some wardens went a whole winter without seeing the men promised to relieve them. That danger has passed, and the forts in the Norrfalian Borderland can take in supplies and send men to one another again. Their wardens have come to the chapter with a proposal: a company that stays on the rolls through the winter, when the levies go home and the roads begin to close.

The captains have brought the names of the knights and bowmen who will take the first watches. The stewards have set aside estate revenues for the forts, although the new company will still have to eat wherever it is sent. The quartermaster has entered its first winter's provisions beside the men on the roll, so the wardens will know what they can draw before the snow comes.

### Two Warrants, One Granary

Among the warrants the veterans brought home is a hospice exemption bearing the Faith seal. The steward of the hospice has come to the chapter with his copy and an empty grain sack. The captain who drew the hospice's stores lays a requisition beside it under the Sword seal, and the two warrants carry the same date.

The captain says his men on the walls were already sharing rations when he sent for the grain. The steward has a list of wounded brothers he must feed through the winter. The chapter can honor the requisition and buy the hospice a fresh supply, or uphold the exemption and put the next levy on the estates already bound to feed the watch.

### Whose Oath Endures?

The chapter bell at Balthazaria rings for a full assembly for the first time since the demand for sole command was read. The clerks have carried the rolls of service back into the hall and laid them open on the long table, and the brothers come forward one company at a time to hear which seal their orders will carry from now on.

<code>[ROOT.GetCountry.Custom('ob_dispute_aftermath')]</code>

When the last company has been read, <code>[ROOT.GetCountry.GetRuler.GetName]</code> asks the clerk to enter the date beside the names, so that nobody can later claim not to have heard.

### Brothers After Battle

At the muster in Balthazaria, the quartermaster calls the companies from the old pay roll while the clerk counts out the wages owed to each. Several captains who broke with the chapter during the contest wait by the gate with their discharge papers in hand, although their names were never struck from the roll.

<code>[ROOT.GetCountry.Custom('ob_dispute_aftermath')]</code>

The captains at the gate ask to swear their oaths again in front of the men who will serve beside them. The officers who kept the chapter's orders want the clerk to read the warrant first and enter each refusal in the record, so that no one can later say the matter was forgotten. The assembled companies are waiting to hear which it will be.

### The Founding Covenant

The clerks have laid two constitutions before <code>[ROOT.GetCountry.GetRuler.GetName]</code>. The clerk leaves space below each draft for the seals it would require.

The first constitution restores a Sword Master to command the companies and a Faith Master to administer the estates, courts, and religious houses. Ordinary military orders need no second signature. Extraordinary contributions and the suspension of sworn exemptions require both seals; the assembled chapter judges disagreements.

The second entrusts both charges to one Lord Protector. Captains and stewards would answer to the same office, whose holder must account for their conduct before the chapter.

<code>[ROOT.GetCountry.Custom('ob_constitution_concessions')]</code>

<code>[ROOT.GetCountry.Custom('ob_warrant_record')]</code>

### Who Shall Wear the Iron Crown?

The clerks lay the toll rolls beside the claims to the Iron Crown. A steward from Herue points out the crossings where the towns used to take their toll disputes before a royal judge, and he leaves the rolls open so that the chapter's captains can see which towns have been paying for the watch while the kings argued.

The stewards would set a king back on the Herulian throne, so long as he swears fealty to the Order and answers for the crossings, although a king who still holds his crown independently may refuse to kneel. The captains would rather have no crown at all between the chapter and the towns it protects. If the lands are already the Order's to settle, they ask that the whole of Herue be governed under the chapter's own seal.

### The False Lights

The convoy sailed from Balthazaria in good order, and by the third night it was strung out along the Herulian coast with a lantern burning at the head of every ship. Below Ternstens the lookouts saw a fire on the headland where the boatmasters have always kept their own light, and the leading grain ship turned in toward it. She struck the rocks a cable's length from shore. By morning her cargo was gone from the beach, although the tide had not taken it, and the escort found the ashes of the fire on a cart at the top of the cliff, where it could be wheeled wherever the village needed it.

### A Charter for the Sword

On the morning the charter is read, the deacons seat <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> beside the envoys of kings, and the clerks of the Apostolic Palace lay out a parchment longer than any the Order has signed since its founding. <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_charter_shannah').GetCharacter.GetName|Y]</code> has read our accounts and heard the Faith Master's answer, and the doors that once admitted us as distant petitioners now stand open.

The charter recognizes the northern watch as a work of the faith. It also asks who will judge a knight who abuses the people he was sent to protect. We may accept the supervision of the See over such cases, or insist that the chapter judges its own servants and carry that answer home to both seals.

<code>[ROOT.GetCountry.Custom('ob_office_duties_19')]</code>

### The Dead Beneath the Snow

The rear guard binds Lanuthua with the rope it brought up for Drow prisoners and carries him down to the chapel below Nimzur, and by the time the jailer arrives with a length of chain, the rope has frozen stiff on his wrists. Lanuthua watches the jailer work. When the lock is closed, he calls the man by the name his mother used for him when he was a boy, which no one in the company has ever heard.

One of the brothers remembers the shield Lanuthua carried to Kiaguthmajnnorr, because he knelt beside him on the field until he stopped breathing. The priests have brought down an older roll from Herue, which names the vampires driven out of the towns in the founder's time and records what the watch was ordered to do with any body that came back from the high ice. The jailer asks whether he should fetch a second man before he locks the chapel for the night.

### What the Ice Remembers

The captain brings the map from Mount Balthazar to the chapel below Nimzur, and Lanuthua asks him to turn it until the north road lies nearest the door. The brothers marked the stair where they came under attack, but Lanuthua shows them a lower passage that comes out above Nordmajnng. The Drow opened it for the Rimebound, he says, and in return the dead told them how the old garrisons answered a call at the gate. When he gives the answer he used to give on watch, the captain asks him to say it again. His own men are still using it.

A rider waits outside while the clerk copies the new road onto the watch map, and the priests have brought dry wood down from the chapel loft. They ask to burn Lanuthua before another man on the burial roll comes asking for a place by the fire, but the captain wants him alive, because the next time the Drow come out of the mountain there may be no one left who can show us how they got there.

<code>[ROOT.GetCountry.Custom('ob_office_duties_21')]</code>

### A Peace That Can Survive Its Makers

The heir's steward brought his late master's seal to the chapter wrapped in a piece of linen. He laid it beside the grain warrant and asked whose name the clerk meant to put on it now. The keeper of the watch brought out a receipt from the winter when that grain had failed to come, and the steward recognized the mark of the village that had made up the load.

The court will enter the watch's share against the estate, so the next heir can see what he owes before the first wagon is called. The surveyors want to walk the boundaries while the old tenants can still tell them which fields went with the warrant. The village has sent a woman who remembers loading that winter's wagon, and she asks the court to pay for what her neighbors sent before it spends the rest on the survey.

<code>[ROOT.GetCountry.Custom('ob_office_duties_22')]</code>

### Watchfires for Those Yet Unborn

At dusk the captain lights the first beacon above Nordmajnng. The next two answer before he has come down from the tower. By the time the last catches, there is light enough to make out the slope where the road from beneath Mount Balthazar comes out. Anyone on that road can now see which heights we hold. If the Drow mean to keep the passage, they have every reason to strike before the forts settle into their new watch.

At the chapter house, the captain lays down a standing order to call out the Northern Watch if the Drow attack. He has one more request. In the last drill, two forts sent their relief companies to the same gate. Give him the men for a few weeks now, he says, and each company will know where to go when it sees the fires. The quartermaster asks for those weeks to bring in grain and enroll replacements. If the roads are cut, he says, the first companies through may be the last for some time.

<code>[ROOT.GetCountry.Custom('ob_office_duties_23')]</code>

### The Shield Before the Crown

The clerk reads the final roll in the temple at <code>[ROOT.GetCountry.GetCapital.GetName|G]</code>. He asks each town's delegate to stand when its obligations are called. The captains have brought the stores account, and their successors can see what will be left for them after this winter.

<code>[ROOT.GetCountry.Custom('ob_ending_constitution')]</code>

<code>[ROOT.GetCountry.Custom('ob_ending_herue')]</code>

<code>[ROOT.GetCountry.Custom('ob_ending_crisis')]</code>

<code>[ROOT.GetCountry.Custom('ob_ending_seal')]</code> <code>[ROOT.GetCountry.Custom('ob_ending_see')]</code>

<code>[ROOT.GetCountry.Custom('ob_ending_deep_host')]</code> <code>[ROOT.GetCountry.Custom('ob_ending_lanuthua')]</code>

<code>[ROOT.GetCountry.Custom('ob_ending_cairn')]</code>

When the last name has been read, the smiths lay the <code>$ob_bastion_shield$</code> on the altar. Every tower sent iron for its forging. The eldest warden turns it over so the delegates can see the names cut into the rim. 'Hold it high,' he says. 'Those are the men who stood here before you.'

The herald is waiting at the temple doors with a proclamation and a second banner. It bears Balthazar's golden seal on red. He asks which name he should read to the people on the steps. They have come from every town in Norrfalia to hear it.

### The Host Beneath the Snow

The northern wardens have sent their tallies to the chapter. Beneath Mount Balthazar, the Drow are drawing spear companies together and laying in grain along a road wide enough for wagons, and the wardens reckon the first host will march as soon as its wagons are full.

The captains ask leave to send brothers below to burn the stores before the companies can take the road. The masters would rather not send men into the mountain on a guess. Before the brothers go, the Order must secure the roads that carry its own grain, keep the watch manned, and learn which passages lead to the storehouses, and until then the clerk will keep the wardens' reckoning in the Northern Chapter Report.

### The Storehouses Burn

The brothers come back with soot on their cloaks. They burned the grain and fodder in the storehouses beside the wagon road and brought down stone across the way. The wardens watched the mustering companies draw apart once it became clear their wagons would go up empty.

The captain lays a bundle of captured letters on the chapter table. The letters name other Drow lords and roads that run deeper beneath the mountain. The clerk enters the breaking of the first host in the chapter book, then makes a second copy of the letters for the watch.

### The Early Host Emerges

A rider brings word from the northern watch. The Drow host of <code>[SCOPE.sC('ob_enemy').GetName|Y]</code> has taken the road and declared war on <code>[SCOPE.sC('ob_target').GetName|Y]</code>. The wagons have gone with the spears, and the hour to break the muster by burning its stores has passed.

The wardens ask for riders to carry the names of both realms to the northern courts. Every tower on the road is to keep its beacon laid and send back word of where the host is seen.

### An End to the First Campaign

Word has reached the chapter that the first host's war is over. The wardens are sending riders from tower to tower to learn which posts still have men, which can be provisioned before the snow, and which will have to be raised again from the foundations.

The clerk will not enter the end of the danger in the chapter book until the Order is at peace, its seat at Balthazaria is secure, and the frontier watch has been restored. The wardens have been asked to bring their rolls and warrants to the chapter when that day comes, because the brothers will want to hear how the watch was kept while the host was in the field.

### The Gathering Disperses

The scouts have come back from the northern roads. They can find no Drow lord who still holds a road by which the first host could reach a northern realm. The spears have scattered, and the wardens report no wagons coming up to follow them.

The clerk asks whose deed he should enter in the chapter book. The scouts tell him to write only what they saw. The first muster has come to nothing, and the wardens will keep their rounds for whatever may yet stir below.

### The Brothers Take the Lower Road

The quartermaster has paid out the gold and called the brothers from the muster roll. With the scouts' maps to guide them, they will take the side passages beneath Mount Balthazar and strike at the grain and fodder laid up beside the Drow wagon road.

The captain asks for 180 days to bring his companies into place and put the storehouses to the torch. He leaves the stewards a tally of the grain he will need from the capital. If the wagons from our own granaries cease to come, the brothers must turn back. If the Drow take the road first, the chance to scatter their muster will be gone.

### The Expedition Turns Back

The captain has sent word up the stair. The brothers cannot finish the raid in time with the provisions they can draw, and he is bringing them home. The pay and provisions already issued have been entered in the chapter accounts.

The stewards may lay in fresh grain and the chapter may send the brothers down again, if the wardens reckon there is still time. Below the mountain the Drow are still gathering their spears.

### One Seal for the Order

<code>[ROOT.GetCountry.GetRuler.GetName]</code> enters the chapter hall at Balthazaria to find armed retainers at the doors and the frontier captains standing together at the far end of the long table. <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetName]</code> stands among them with a written ordinance and does not sit when the greetings are done. The officers have kept their swords, which no brother has done in that hall since the founding.

The ordinance gives <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code> sole command of the brotherhood. Frontier appointments, stores, and orders of war would all pass beneath one seal, and the second seat would be left empty. <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code> calls it the only answer to the emergency in the north, where the watch cannot wait on two signatures while the Drow bring their wagons up. To <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code>, it is a demand to surrender an office both Masters swore to share, and the captains standing behind the Sword Master have made it plain what happens if the answer is no.

If <code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> yields the seal, <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code> will rule the Order as its single protector. A refusal will bring the quarrel to arms, since the challenger has already told the frontier companies to be ready to march under a rival chapter in civil war. The brothers in the hall are waiting for an answer.

### An Ultimatum Without a Rising

<code>[ROOT.GetCountry.GetRuler.GetName]</code> has refused the demand for sole command, and <code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetName]</code> could not raise a rival chapter in the field. The captains who had promised their companies stayed in their barracks when the order came, and the forts that were meant to open their gates kept them shut.

<code>[ROOT.GetCountry.MakeScope.GetVariable('ob_rival').GetCharacter.GetFirstName]</code> keeps the second seat, because the chapter has no one else to give it to. The clerk enters the ultimatum, the refusal, and the empty field in a single entry, and the masters tell him the matter is closed.

### All the North Beneath Our Watch

The clerks have copied the rolls of the peninsula, the borderland, and Great Herue into the registers of Norrfalia. Each town has sent someone who can read the old account and tell the chapter which dues were paid in grain and which were paid in service.

The delegates ask for two investments from the common treasury. They have brought the surveys with them, and they would like the first work begun while the men who walked the boundaries are still here to point them out.

### The Shield and the Iron Crown

For more than two centuries the knights of Yvius Balthazar have kept the northern watch. The first brothers took their oaths beside the tribes who had helped their founder drive the Drow back beneath the mountains, and the grandchildren of those tribes still send grain and sons to the same towers.

When the kings of Herue fell to fighting over the Iron Crown, brothers of the Order took service on both sides of the quarrel. At Kiaguthmajnnorr in 996 LC the Order held the field against the Drow, although neither of its masters lived to see the companies come home. Five years later their successors are still answering for the wagons that never reached the line, and the watch has begun to report wagons of another kind on a road beneath the mountain.

### ob order mission CRITERIA

This mission will be completed when we have restored the strength of the Order, settled its leadership, and established a lasting watch over the north.

### Gather The Broken Lances

The veterans of Kiaguthmajnnorr are coming home to <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> with their families, and the clerks have already run out of room on the billeting rolls. Receive them at the capital and decide what the chapter owes them. The quartermaster has brought the northern garrison rolls as well, since the men still on the walls have been waiting longer than anyone.

### The Public Inquiry

Both masters of the Order fell at Kiaguthmajnnorr before the reserve or the supply wagons reached the line. Convene an inquiry at the capital's Court of Law and hear the survivors in front of the families of the dead.

The captains say the stewards kept the grain under lock. The stewards want the men who signed for the wagons to say where they went. The Order held the field that day, and the widows want to know what it cost to hold it.

### Bread Before Sermons

The bakers of <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> have begun to buy flour by the day, since no one will sell them a week's worth before the next convoy is in. Open a granary, keep grain coming into the capital, and fill its reserve far enough that one late convoy no longer empties the ovens.

### Summon The Claimants

Win the confidence of two claimants to Herue and bring their rulers to the chapter table. Hear their disputes over the frontier before deciding whether to back a crown or put the roads under the Order's captains.

### The Grain Covenant

The merchants who kept the capital in bread through the winter want a quay of their own at Balthazaria, and they want the chapter's word on what it will charge them there. Build them a port and keep two grain imports coming into the Order's lands, and the factors will put their terms before the chapter as a covenant that the next master cannot quietly forget.

### The Short Measure

The quartermaster on the northern wall has started weighing the covenant sacks before he signs for them, and he says they have been coming up light all winter. Give the capital a market where the chapter can keep a measure of its own, and let the clerks spend a season weighing every cargo that comes off the quay before anyone is accused.

### The Dreaming

For seven nights the Order's ruler has dreamed of towers going dark one by one. The old teachers at Cheshme know the folk spell of Dreaming and could show the chapter which towers those are, while the brothers who go beneath Mount Balthazar can bring back a map of the roads that run below them. Either account will give the chapter a place to begin its watch.

### Where The Darkness Gathers

The shepherds of Ridkiath no longer graze their flocks near the passages beneath Mount Balthazar, because the ewes that stray inside do not come back out. Secure the village and station a company there strong enough to follow the lower road into the mountain and carry its own wounded home.

### The Winter Watch

With the first Drow muster resolved, the wardens want a standing company to relieve the northern garrisons through winter. Secure two fortified territories in loyal provinces of the Norrfalian Borderland so the company has posts it can rely on.

### An Accounting Of Command

The Sword Master has requisitioned stores that the Faith Master exempted for the hospice. Bring the warrants and accounts to Balthazaria and decide who must bear the cost, since a brotherhood with two lawful seals ought to agree on what each of them may promise. Once the warrants have been heard, the brothers can be called to the chapter one at a time.

### The Chapter Of Broken Seals

The Sword Master has brought an ordinance that would place the brotherhood under a single seal, and the captains who signed it are waiting to hear it read. Call the chapter to Balthazaria and have the demand read aloud.

You can call the chapter at once, or first spend time gathering sworn brothers, securing the beacons, or seeking a charter from the Shannah. Once the ordinance is read, any preparations still unfinished are bypassed, and you must decide whether to yield the seal, refuse it, or appeal to the See if it will hear you.

### Who Shall Wear The Iron Crown?

Settle the Iron Crown beneath the Order's authority: preserve a subordinate king, or govern Herue directly. An independent ruler must submit or be overcome before the northern union can be completed.

### Convoys For The Long Winter

The roads into Herue can carry a summer harvest, but they will not keep the inland towns supplied once the snow closes the passes. Once the Iron Crown is settled, fit out a convoy fleet at Balthazaria, with timber for repairs and salt to keep the provisions through the winter. The boatmasters of Dalanmajn will sail with it, although they warn that they lose a ship on the headland below Ternstens nearly every winter, and they no longer believe it is the weather.

### A Peace That Can Survive Its Makers

An estate in the borderland has passed to an heir who says his father's grain promise died with his father, and three of his neighbors are waiting to see whether the chapter agrees. Tie every contribution to the land rather than to the man who holds it. The settlement only holds if every state of the Order is loyal enough to accept it, and if the chapter can pay the surveyors who will walk the boundaries.

### Watchfires For Those Yet Unborn

The wardens know which forts can hold through winter. Now they need reliefs that can find those posts when a beacon goes up. Keep the two loyal forts ready and set the men to drill in the borderland or at Balthazaria. If the smiths have already armed the watch, the captains can muster from their rolls. Set aside pay, food, and men for the companies who will answer the fires. Lighting the full watch will be seen from below the mountain.

### The Shield Before The Crown

Bring the delegates of Norrfalia to the capital's temple. The chapter must read its covenant, name the men who will hold the watch, and enter what the towns owe them before the next winter.

### The Northern Chapter Report

Drow Invasion Threat <code>[GuiScope.SetRoot(Player.MakeScope).ScriptValue('ob_report_threat')|0]</code> / 100
<code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_report_threat_meter')]</code>
<code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_report_crisis')]</code>
While the early host is mustering, threat rises by 5 every half-year, and expeditions can hasten or delay it. The early host invades at 100 Threat.

Order Preparedness <code>[GuiScope.SetRoot(Player.MakeScope).ScriptValue('ob_report_preparedness')|0]</code> / 100
<code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_report_preparedness_meter')]</code>
Each requirement below contributes 25. Losing food lowers preparedness.
Roads agreement: <code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_status_roads')]</code>
Grain covenant and 200 capital-state food: <code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_status_grain')]</code>
Common watch: <code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_status_watch')]</code>
Intelligence: <code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_status_intel')]</code>
Expedition: <code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_status_expedition')]</code>
Launch through Break the Mustering Host: rank-scaled gold, 2 manpower, and 180 days. At 100 preparedness, launch the expedition when you have the resources, no civil war, and threat below 100 throughout the expedition. Keep the food reserve throughout. Only a completed expedition prevents the early host.<code>[GuiScope.SetRoot(Player.MakeScope).GetRootScope.GetCountry.Custom('ob_report_deep_host')]</code>

### Break the Mustering Host

Commit gold based on realm rank and 2 manpower to a 180-day expedition to burn the Drow storehouses. Finish before threat reaches 100 while retaining the grain covenant and 200 food in the capital's province. The raid breaks the first muster.

### Muster the Northern Watch

Spend gold based on realm rank and 2 manpower to raise six cohorts for up to two years during a war against the Drow. The muster ends when that war ends. Cooldown: ten years.

### Reconsider the Herulian Settlement

Review our intended settlement if a claimant has disappeared or circumstances have changed. Earlier expenditure is not refunded. Review is available once per year.

### All the North Beneath Our Watch

Enter the northern rolls in one register and approve 2 free province investments and 5 Political Influence.

### The Receipts and the March Order

On the second day of the inquiry, the clerk puts the march order and the signed receipts on the same table. The witnesses agree that the reserve stayed behind the walls and that no supply wagons reached the line at Kiaguthmajnnorr. A captain says the stewards held back the grain, and from the gallery a widow asks him which captain signed for the wagons. When he turns to find the receipt, she asks him to read her husband's name from the roll as well.

The Sword Master, <code>[ROOT.GetCountry.GetCoRuler.GetName|Y]</code>, asks the clerk to call the steward who demanded a second warrant. The Faith Master, <code>[ROOT.GetCountry.GetRuler.GetName|Y]</code>, asks to hear from the captains who signed for stores before the reserve was ordered out. A signature shows who drew the supplies, but the receipts do not say where the wagons went after that, and neither master will let the chapter reach a conclusion until their own witnesses have spoken.

<code>[ROOT.GetCountry.GetRuler.GetFirstName]</code> calls a recess before the benches can shout each other down. The two sets of witnesses could be examined together, but it will cost favors on both benches to arrange. The stewards have already offered their votes for another course, if the captains are made to answer for the receipts in front of the gallery. The clerk will ask the chapter for its verdict in the morning.

### The Verdict at Kiaguthmajnnorr

The clerk reads back what the witnesses could agree on. The reserve never reached Kiaguthmajnnorr, and the supply wagons were still behind the walls when the line broke. The brothers rallied before dusk and held the field, but by then both masters were dead.

The Sword Master puts a finger on the entry where the steward asked for a second warrant. The Faith Master turns the page to the captains who drew stores for their own companies. A woman in the gallery asks which of those names will still be signing orders tomorrow, and the clerk waits with his pen over the book for the chapter's verdict.

### The Concord of the Two Seats

The verdict at Kiaguthmajnnorr cleared the captains and gave them greater authority to muster and train the Order's companies.

### The Chapter Accounts

The verdict at Kiaguthmajnnorr cleared the stewards and strengthened the chapter's oversight of dues, supplies, and the watch's wages.

### The Accounts Laid Open

The chapter has answered publicly for its failings. The towns give more willingly to an Order that has earned their trust.

### The Brotherhood Preserved

The old officers have been spared public disgrace and charged with setting the watch in order.

### Beneath the Mountain

At Ridkiath, the captain has the brothers count off before they enter the passage beneath Mount Balthazar. A few hundred paces in, the floor gives way to steps wide enough for four men abreast, and someone has swept them clean. At the foot of the stair the brothers find an iron spike driven into the wall at shoulder height, then another below it, and another, so that there are hooks for lamps all the way down.

The captain asks for a man who can draw. If they stop to mark every side passage and set ropes on the steep ground, they will have a road back for the wounded. If they press on, they may reach whoever tends those lamps before word of their coming goes ahead of them.

### The Army Beneath the Mountain

From the mouth of a side passage, the brothers can see an army mustering on the floor of a cavern. The Drow have set their spear companies in ranks below a road cut into the rock. Beyond them, carts stand loaded with grain and spare bowstrings. A file of men is already hauling the first cart up the road toward the surface.

The captain calls up the men with the strongest shields. They can charge down the road and reach the carts before the Drow have time to turn their ranks. The scouts have also found a ledge above the camp. A company sent that way could get behind the spearmen and set the loads alight while the rest of the brothers hold their attention from the road.

### Torches in the Daylight

The sentries at Mount Balthazar hear the brothers before they see them. The men at the front call for water. Those behind them ask for hands to carry the wounded up the last stair. At the mouth of the passage a clerk starts taking names, and the captain makes him leave room on each page for men who may still be on their way.

Among the things brought up from below is a drawing of the road the Drow cut for their army. It is broad enough for wagons almost to the surface. The captain tells the clerk to make a copy for the watch as soon as he has finished with the names.

<code>[ROOT.GetCountry.Custom('ob_cave_threat_outcome')]</code>

### The Crown Beneath the Seal

An envoy of the Balthazarian Order has come to court with a short letter under the chapter's seal. The knights will recognize our right to the Iron Crown if our ruler swears fealty to the Order and keeps the northern roads in its name. The throne would remain ours, although its future would be bound to whatever union the knights mean to build in the north.

The envoy has been told to wait for an answer. A refusal would not cost us a single field the Order does not already hold, but its claims on our lands would stay in force, and the knights have shown before that they are willing to press them.

### Herue Refuses the Seal

The envoy has come back from Herue with our letter still unsigned. The king will not kneel to the Order, the Iron Crown remains his own, and our claims on Great Herue stand unanswered. The chapter must bring these lands under its authority by treaty or by war before the northern union can be proclaimed.

### A Crown Beneath Our Seal

The envoy has come back from Herue with the king's oath beneath his seal. The Iron Crown stays on its owner's head, and the kingdom now answers to the Order as its client. When a united Norrfalia is proclaimed, the king's separate court will be folded into it, and the clerks have already begun copying his tax rolls into the chapter registers.

### Demand Herue's Submission

Offer the independent king recognition in exchange for becoming our client. Refusal leaves our territorial claims in force.

### Names in the Frost

Voices speak through locked doors. Men desert the night watch rather than hear their names called from the dark.

### The Chapel Reconsecrated

The corrupted chamber is sealed and the watch renewed under the Shannah's rites.

### The Grain Covenant

Regular grain imports let the capital keep larger reserves and collect more revenue at its markets.

### The Open Harbors Charter

Predictable duties and protected warehouses keep supplies moving through the northern harbors.

### The Chapter Weighers

A chapter clerk with the Order's own bushel stands on every quay, and no cargo may be sold until he has weighed it.

### The Closed Quays

The ships of the house of Vaskarn have been turned away from the Order's harbors, and the other factors are charging more for the risk of sailing north.

### The Tracks Above Nordmajnng

At <code>[GetProvince('(int32)1153').GetName|G]</code>, the captain spreads the map from Mount Balthazar over the rail of a sheep pen and asks the patrolman to show him where the Drow left the road. The man points up the pass. They carried their wounded as far as the first turn, he says, and the next morning he found the litter there with its straps cut and the tracks going on uphill without it.

A shepherd offers to take the brothers around by the summer paths once his sons come down from the high pasture, since anyone watching the pass will be watching the road. One of the veterans who went beneath the mountain puts his thumb on the last turn marked on the map. The wind has already filled half the prints, he says, and in three days there will be nothing left to follow but the shepherd's guesses.

### The Creature in the Ice

Above Nordmajnng the tracks leave the snow and go into a cleft in the rock, and the brothers follow them down by torchlight until the passage opens into a gallery shored with Drow timber. At the last turn of the trail a wounded man sits against the wall with his knees drawn up. When the captain brings his torch closer, the man asks him to put it out, and the captain knows the voice before he sees the face. He stood beside Lanuthua in the line at Kiaguthmajnnorr, and he was there when Lanuthua's name was read on the burial roll.

Before anyone can lay a hand on him, ice breaks from the roof of the gallery and buries the men at the back of the file. The Drow who left their wounded in the snow have been waiting in the side passages ever since, and by the time the captain has turned the shields, the only way back to the daylight is a stair held by the rear guard and the shored passage below it.

The sappers say they can knock out the props and bring the roof down on the Drow road, but the rear guard will have to hold the stair until the timbers fall, and some of them will be on the wrong side when they do. The rest of the brothers are already lifting the wounded onto their shields. If the column climbs now, everyone who can still be carried will reach the surface, and the road will stay open behind them.

### The Bell at the Northern Watch

The rider who carried the warning north hears the bell at the watch before the walls come into sight. It is still ringing when he reaches the last rise, though no one on the walls is answering it, and the Rimebound are already inside the gate. The garrison opened it to men who came up the road in the cloaks of the watch, speaking in voices the sentries knew, and by the time the wardens understood who was speaking, the dead were on the stair and the living were running for the trees.

The rider turns his horse before the bell stops and comes into <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> before dawn with frost in his cloak. The gatehouse is lost, he tells <code>[ROOT.GetCountry.GetRuler.GetName|Y]</code>, and the bridge below it is in their hands. The men who escaped are gathering at the next fort, and they are asking whether the chapter means to come for them.

### The Relief at the Gate

The bridgekeeper sends word that the Rimebound have reached the far bank. The sentry there heard his own brother give the watchword from the dark, and he knew the voice before he could see the face, because his brother always drew out the last syllable. He buried that brother after Kiaguthmajnnorr.

The farms on the far side are emptying toward the bridge, and the carts are coming two abreast. There is pitch enough on the span to burn it, which would close the crossing to the Rimebound and to any Drow wagons behind them, but the families who have not yet reached it would have to take their chances at the ford. The bridgekeeper asks how long he should wait. On the near bank he can hear the relief company coming up the road, though it is still some way off.

### The Blade That Would Not Thaw

The brothers bring the Rimebound captain's sword to <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> wrapped in a horse blanket, and the armorer has to cut the wool away where it has frozen to the steel. Names are scratched into the blade from the hilt to the point. They are the names on the roll of the northern watch, and the armorer stops at one halfway down. That man bought a buckle from him yesterday.

The chaplain asks <code>[ROOT.GetCountry.GetRuler.GetName|Y]</code> to lay the Rimebound Blade beneath an altar, where someone will be praying over it at every hour. The captain who brought it in would rather have a scabbard made and wear it himself, but first he asks to see the watch roll, so that he can learn how many of the names on the blade are still answering at muster.

### Rimebound

One of the ice vampires King Shraldearjn Walantidottir banished to the northern mountains. The exiles learned to raise walls of frost against the wind and call their dead back from beneath the snow.

### Endowment of the Winter Watch

The chapter has assigned estate revenues to the upkeep of the forts that shelter and supply the Winter Watch.

## omni yedidyhan covenant

*Mod source `localization/english/Omniluxia/omni_yedidyhan_covenant_l_english.yml`*

### Yedidyhan's Covenant

When <code>[SCOPE.sChar('selected_mage').GetName|Y]</code> sent for <code>[SCOPE.sChar('target').GetName|Y]</code> after supper, the servants left two cups and a jug at the table. By the time the lamps in the passage were put out, the wine was still standing where they had set it, and the courtier had begun to ask why the door was barred.

The vampire has a room ready with shutters that can be fastened from inside. If the courtier takes the covenant, there will be a fever first, and the household will have to be persuaded to leave food at the door and keep its questions for the morning. There is still time to call for the wine and let the courtier go home.

### When the Fever Broke

For a month the servants left a tray at the door of <code>[SCOPE.sChar('target').GetName|Y]</code>, and each evening they carried it away as full as when it came. This morning someone had drawn the bolt from within, and the servant who went to open the shutters found the courtier standing behind the door, asking when the sun would set.

The household has been told that the fever broke during the night. There are duties waiting at court, and the servants want to know which of them can be moved until after sunset. They have already taken the supper tray away.

### The Cup Left Full

<code>[SCOPE.sChar('target').GetName|Y]</code> heard what <code>[SCOPE.sChar('selected_mage').GetName|Y]</code> had to offer and asked for the door to be opened. The courtier made it as far as the outer passage before a servant remembered the cloak left beside the table. By then there was nobody at the gate to take it.

When the cloak was sent back in the morning, the household took it at the door and sent the messenger away. There has been no answer to the summons to court.

## omni shannah favor

*Mod source `localization/english/Omniluxia/omni_shannah_favor_l_english.yml`*

### Cultivate the Shannah's Favor

Begin three encounters over the coming months. Gifts and services earn favor, up to 100. This does not create friendship. One cultivation attempt per year.

### Cultivate the Shannah's Favor

Open a private audience to build and spend favor with this Shannah.

### Apostolic Blessing â€” 20 Favor

+10% omen power for five years. Favor covers the full cost; ordinary power cooldowns do not apply.

### Holy Mission â€” 30 Favor

+25% pop conversion speed for five years. Favor covers the full cost; ordinary power cooldowns do not apply.

### Recognize Your Crown

Gain +10 legitimacy and mutual +25 opinion with all other landed Helluvian realms while the monarch remains on the throne. Requires 40 Favor to petition. On approval, the petitioner pays 25 political influence and the Shannah pays 10 political influence. Refusal costs 10 Favor and delays another petition of this kind for one year.
Human Shannahs choose whether to approve. Current AI approval: <code>[GuiScope.SetRoot( Player.MakeScope ).ScriptValue('omni_sf_ai_acceptance_chance')|0]</code>% (adjusted by traits).

### Grant Absolution

Remove 10 aggressive expansion. Requires at least 5 AE. Each realm may be absolved once every ten years. Approval costs 50 Favor. Refusal costs 10 Favor and delays another petition of this kind for one year.
Human Shannahs choose whether to approve. Current AI approval: <code>[GuiScope.SetRoot( Player.MakeScope ).ScriptValue('omni_sf_ai_acceptance_chance')|0]</code>% (adjusted by traits).

### Excommunicate a Ruler â€” 85 Favor

Condemn another Helluvian realm, enabling War of Penance. Favor covers the full cost; ordinary power cooldowns do not apply.

### omni sf 1

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the doors of the Shannah's court open more readily to some petitioners than to others. Beyond the public audience chamber, stewards remember who repaired a leaking temple roof, who paid for the feast, and who came bearing only a very long speech. A ruler of <code>[ROOT.GetCountry.GetName|T]</code> should surely be remembered for the right reasons.

Gifts and quiet services may win us a place among the familiar faces. Yet this understanding belongs to two living rulers; neither an heir nor a successor is obliged to remember it.

Court standing: <code>[ROOT.GetCountry.MakeScope.Var('omni_sf_favor').GetValue|0]</code> / 100 Favor. Submitting a petition spends Favor immediately, even if refused. Ordinary Shannah power costs and cooldowns do not apply.

### omni sf 2

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our envoys have found another Shannah willing to receive them. The servants are gracious, the refreshments excellent, and someone has already asked whether we intend to become regular visitors.

Our present patron will hear of this, of course. Years of carefully remembered courtesies can become forgotten remarkably quickly when their author is seen at another table.

Changing patrons forfeits our existing Favor. The annual cultivation cooldown still applies.

### omni sf 11

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, a temple steward has arrived with a cracked roof tile, a list of repairs, and an impressive account of how many prayers are interrupted whenever it rains. A donation from <code>[ROOT.GetCountry.GetName|T]</code>, he assures us, would be remembered before Hellas and entered very neatly in the public accounts.

After the steward leaves, a second messenger lingers by the door. The Shannah's household also has expenses, it seems, though these require neither roof tiles nor public accounts. Shall we pay for a dry sanctuary, or a warmer welcome behind closed doors?

Temple patronage earns 10 Favor, plus 5 with a Pious or Devout Shannah. The private purse earns 15 Favor, plus 5 if Corrupt; a Righteous Shannah sends it to the temple and we lose 5 Favor instead. Both gifts come from our treasury.

### omni sf 13

You will scarcely believe the offer, my <code>[ROOT.GetCountry.GetRulerTitle]</code>! An animal merchant waiting outside <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> claims to possess a beast fit for the greatest court in the world. Its coat is splendid, its appetite prodigious, and its arrival at the Shannah's residence would require the removal of a perfectly respectable door. The merchant considers this last point a recommendation.

A sculptor offers a quieter tribute: a carved scene of Hellas tending the Inner Flame of the humble. It would stand in the sanctuary long after the merchant's marvel had eaten its third keeper out of house and home. Both promise to make our generosity memorable. Which memory should we purchase?

The beast earns 15 Favor, reduced to 5 with a Miserly Shannah. Religious art earns 10 Favor, plus 5 with a Generous Shannah.

### omni sf 14

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, a little sheet of verses has made its way from the taverns to our own audience chamber. Its author has discovered that a rhyme about the Shannah's robes sells rather better than a sermon, and now even the servants are trying not to laugh.

Our orators urge us to defend the dignity of the office before the joke becomes an insult repeated across <code>[ROOT.GetCountry.GetName|T]</code>. Other advisers know men who can persuade the poet to discover a less troublesome subject. A public declaration would carry our name; the other arrangement would, naturally, require discretion.

A public defense earns 10 Favor, plus 5 if our ruler is Silver-Tongued. Silencing the critic earns 15 Favor, plus 5 with a Vengeful Shannah, at the cost of Corruption and Tyranny.

### omni sf 12

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our envoys no longer need to explain whom they represent. A steward finds them seats, a clerk sets aside their letters, and the Shannah's attendants speak of <code>[ROOT.GetCountry.GetName|T]</code> with a familiarity that was absent a few months ago. Our attentions have done their work.

No oath has been sworn and no friendship proclaimed. Still, a petition placed in a familiar hand is less likely to gather dust. When we next require an exercise of Helluvian authority, the court will remember our generosity.

Earned Favor is available in the Shannah's Court until spent or either ruler leaves office. Petitions cost Favor alone; valid recipients are still required.

### omni sf 15

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the next audience will not take place. Our messengers have returned with unopened letters: death, succession, captivity or absence has closed the passage through which our carefully chosen gifts were to travel. The servants can promise nothing, and the doors remain shut.

There is little dignity in asking for a donation back. The treasury must bear what has already been spent, and our envoys must wait for another opportunity to make themselves welcome.

This cultivation attempt ends. Gifts are not refunded, and the annual cultivation cooldown remains.

### omni sf 30

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the clerks have brought us a list of Helluvian rulers whose conduct might bear closer religious examination. There is room on the parchment for charges of impiety, contempt for sacred authority, and several offenses that our diplomats have only recently thought to describe in such terms.

A word from the Shannah could turn our quarrel into a matter for every faithful court. Before we ask for that word, however, we must choose whose name is to be written beneath the accusations.

Five eligible rulers are shown at a time. Submitting this petition costs 85 Favor, even if refused, and enables the War of Penance. Favor covers the full cost; the ordinary excommunication cooldown does not apply.

### omni sf 50

An envoy bearing the seal of <code>[SCOPE.sChar('omni_sf_request_patron').GetName|Y]</code> has asked for a private audience. After the customary compliments, the visitor recalls the gifts and services once offered to our court. Now, it seems, their author would like to be remembered in return.

The petition asks us to exercise Helluvian authority. Our clerks await a decision, their pens poised above the register; the envoy watches rather more closely than courtesy requires.

We may grant or refuse. The Favor has already been paid; refusal does not refund it. Favor covers the full cost; the recipient must still be valid.

### omni sf 53

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our petition has returned with its ribbons intact and its seal unbroken. Somewhere between its drafting and the final audience, circumstances changed. The clerks will not prepare a proclamation that the Shannah can no longer lawfully issue.

### omni sf 54

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the Shannah has answered. The letter praises our devotion, remembers our generosity, and spends a remarkable number of lines approaching the word that matters: no.

Our envoy reports that the refusal was delivered with every courtesy. The doors remain open, the servants remain agreeable, and our petition remains ungranted. We may decide for ourselves how much comfort there is in that distinction.

The Favor paid for this petition is not refunded.

### omni sf 55

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the seal is set! A messenger has brought the Shannah's proclamation, and our clerks are already preparing copies for the courts that must hear it. What began with gifts and whispered recommendations now bears the full dignity of Helluvian authority.

The public document says nothing of earlier kindnesses. Those belong to the quieter register kept between our courts, where an obligation has now been answered.

The requested act has been granted using the Favor already paid on submission.

### omni sf 56

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, someone has been reading the wrong ledger aloud. Copies of our private arrangements are passing between courtiers, each accompanied by a very pious expression of concern. Donations once praised as generous are now being weighed against the Shannah's recent proclamation. The sums, our enemies observe, are remarkably instructive.

The religious act stands. Our reputation is proving less durable. Even those who benefited from the arrangement have discovered reasons to deplore it in public.

### omni sf 60

An envoy from <code>[SCOPE.sCountry('omni_sf_petitioner').GetName|Y]</code>, bearing the seal of <code>[SCOPE.sChar('omni_sf_request_patron').GetName|Y]</code>, has brought a new petition before the Shannah.

You may review it now or hear the appeal later through Review Petitions in the Helluvian Faith window.

### omni sf 61

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the Shannah has refused our petition. The letter praises our devotion and remembers our generosity. The envoy assures us that the court will hear the matter again in a year.

Refusal costs 10 Favor and delays another petition of this kind for one year.

## omni shannah papal actions

*Mod source `localization/english/Omniluxia/omni_shannah_papal_actions_l_english.yml`*

### Excommunicate

Condemn this Helluvian country. Costs 75 political influence and 5 Shahanat Authority. Other existing Helluvian countries lose 50 opinion of it, and independent Helluvian countries may declare a War of Penance while the condemnation remains. Excommunication survives succession. May be issued once every 365 days. The target also suffers -10% happiness for pops of its state religion until the sentence is lifted.

### Lift Excommunication

Restore this country to communion for free. Removes its excommunication opinion penalties and prevents further Wars of Penance against it. Existing wars continue. This action has no cooldown. Also removes the -10% state-religion happiness penalty. The recipient gains +20 opinion of our realm (fading over five years).

### Apostolic Blessing

Grant +10% omen power for five years. Costs 25 political influence. The Shannah may grant one blessing per year; an existing blessing cannot be renewed early. The recipient gains +20 opinion of our realm (fading over five years).

### Recognize the Crown

Offer crown recognition to this Helluvian monarch. Gain +10 legitimacy and mutual +25 opinion with all other landed Helluvian realms while the monarch remains on the throne. If the offer is accepted, the recipient pays 25 political influence and the Shannah pays 10 political influence.

### Grant Absolution

Forgive worldly transgressions: remove 10 aggressive expansion. Costs 25 political influence. Each country may receive absolution once every ten years; the Shannah may grant it once per year. Absolution does not lift excommunication. The recipient gains +20 opinion of our realm (fading over five years).

### Holy Mission

Sponsor clergy abroad: +25% pop conversion speed for five years. Costs 50 gold and 25 political influence. The Shannah may sponsor one mission per year; an active mission cannot be renewed early. The recipient gains +20 opinion of our realm (fading over five years).

### Excommunicated

The Shannah has cast this country out of communion. Helluvian countries may wage a War of Penance against it. Existing Helluvian countries received -50 opinion when the sentence was issued. The sentence survives succession until the Shannah lifts it. Pops of the state religion suffer -10% happiness while this sentence remains.

### War of Penance

Punish a Helluvian country excommunicated by the Shannah. Victory is determined by battles; territorial concessions require a negotiated peace.

### War of Penance

Punish a Helluvian country excommunicated by the Shannah. Victory is determined by battles; territorial concessions require a negotiated peace.

### War of Contested Accession

Fight over the reigning Shannah's claim to office. Victory is determined by battles.

### War of Contested Accession

Fight over the reigning Shannah's claim to office. Victory is determined by battles.

### The Powers of the Shannah

Consult a free guide to the authority of the Shannah: excommunication, reconciliation, blessings, recognition of crowns, absolution, holy missions, and the Omostthanat. Reading this guide spends no resources and uses no powers.

### The Authority of the Shannah

The cleric waiting beside the great ledger has ink on both sleeves and the weary expression of a person who has explained the same matter to three ambassadors already. At the mention of the Shannah, however, the back straightens. There are crowns enough in the world, the cleric observes, but only one office claims to speak for the Creator of All Things That Can Never Be Known. Even kings find it prudent to listen.

From the Apostolic Palace at Ddu-Nuinop come blessings, pardons, and sentences that can make a ruler's own subjects question the safety of their souls. A favorable word can steady a crown; an unfavorable one can give a neighboring king a remarkably pious reason to sharpen a sword. The ledger contains examples of both.

Select a subject below. This consultation is free. The six powers are used through foreign rulers' character windows by a landed Helluvian country whose ruler bears the Shannah trait. Favorable powers require a Helluvian recipient in communion; none can target the issuer's own country, and no additional diplomatic-range limit applies. Each use is announced throughout the landed Helluvian world. AI Shannahs hold a council every three years, preserving 50 political influence and 250 gold after spending; ordinary powers still need eligible targets and sufficient resources. If none can be used, the council's pastoral duty supplies a free blessing or reconciliation so another eligible Helluvian realm hears from the palace at each council.

### Excommunication

The cleric turns to a page whose margins are crowded with names. Some have been carefully crossed out. Others have been restored in a different hand. A crown, we are told, provides very little protection when a priest begins asking whether its wearer has abandoned Hellas. The Shannah need only pronounce the sentence; the condemned ruler must then explain it to an entire kingdom.

At foreign courts, old grievances suddenly acquire the dignity of religious duty. At home, the faithful wonder whether obedience to their sovereign imperils their souls. It is a dangerous thing to place between a ruler and the people who fill the granaries, pay the taxes, and carry the spears.

Excommunication costs 75 political influence and 5 Shahanat Authority; the issuer may pronounce one sentence every 365 days. Other existing landed Helluvian countries receive persistent -50 opinion of the target, which also suffers -10% happiness for pops of its state religion. The sentence survives succession until lifted. Independent Helluvian countries in communion gain a claim-free War of Penance against the Helluvian target: battle-based warscore, -10% province conquest cost, and ordinary negotiated peace. Normal diplomatic restrictions apply. Victory does not lift the sentence. Later Helluvian countries gain CB access, but not the historical opinion penalty.

### Lifting Excommunication

The next page is considerably cleaner. Once a ruler has been condemned, the cleric explains, everyone discovers a great interest in the precise wording of a pardon. The court wants its dignity restored, the priests want their authority acknowledged, and the neighbors would prefer that no one mention the troops they have been gathering.

Still, the Shannah may open the door that was closed. A new letter is read before the faithful, the sentence is withdrawn, and a ruler who yesterday stood outside communion may once again claim a place among the children of Hellas. Whether forgiveness reaches the hearts of old enemies is another question; the palace can withdraw its decree more easily than an army can forget its losses.

Lift Excommunication is free with no cooldown, and can target a condemned foreign country even after it converts. It removes the sentence, its historical opinion penalties, and its -10% state-religion happiness penalty. New Wars of Penance become unavailable; existing wars continue. Conversion alone does not remove the sentence or its penalties.

### Apostolic Blessing

There is a brief disagreement outside the chamber over which ambassador arrived first. Both, it seems, have come to ask whether the Shannah has looked favorably upon their master's devotion. The cleric closes the door before either can explain just how devout that master has become.

An Apostolic Blessing travels farther than a court compliment. Priests repeat it before their congregations, officials arrange particularly impressive observances, and the favored ruler makes certain that no one mistakes whose piety has attracted the attention of Hellas. Even a well-established throne benefits from having heaven mentioned approvingly in the same sentence.

The blessing costs 25 political influence and grants a foreign Helluvian country in communion +10% omen power for 1,825 days. The issuing country may grant one every 365 days. An active blessing cannot be renewed early. When an AI council can perform no ordinary action, its pastoral duty grants a free blessing to another Helluvian country in communion, refreshing an existing blessing if necessary. If every eligible foreign realm is condemned, the council instead lifts one sentence.

### Recognizing a Crown

A clerk brings in a petition decorated with a family tree of extraordinary length. Its owner wishes the Shannah to recognize a crown, and has apparently decided that the safest argument is to name every ancestor who ever possessed a respectable horse. The palace has seen worse claims.

What matters is the answer. When the head of the Helluvian faith acknowledges a monarch, doubtful subjects hear that their sovereign's rule has received sacred approval. Rival claimants may continue to mutter, but they must now do so in disagreement with a rather important priest. The newly recognized court generally remembers the favor.

Gain +10 legitimacy and mutual +25 opinion with all other landed Helluvian realms while the monarch remains on the throne. On approval, the petitioner pays 25 political influence and the Shannah pays 10 political influence. The Shannah may issue one recognition every 365 days, and each monarch may be recognized once in their lifetime. A court petition requires 40 Favor.

### Granting Absolution

The cleric lowers the voice slightly. Rulers, we are informed, occasionally discover that their victories have been misunderstood. A burned town becomes an unfortunate necessity, a broken promise becomes a matter of interpretation, and the conquest of a neighbor becomes a burden accepted with the greatest reluctance. Such explanations arrive at the palace with remarkable regularity.

The Shannah cannot rebuild every town or return every disputed field, but a public pardon can persuade the faithful that the offender has been heard and forgiven. There will always be some who call this convenient. They are seldom the ones requesting the pardon.

Absolution costs 25 political influence and removes 10 aggressive expansion from a foreign Helluvian country in communion with at least 5 aggressive expansion. The issuer may grant it every 365 days; each recipient must wait 3,650 days between pardons, regardless of who holds the office. It does not lift excommunication.

### Sponsoring a Holy Mission

Beyond the chamber, a small party of clergy is arguing over the weight of its baggage. Books, vestments, provisions, and a seemingly indispensable collection of ceremonial vessels have all been declared essential. The cleric assures us that a Holy Mission is a serious undertaking, although the mule charged with carrying it may have formed another opinion.

With the Shannah paying for the journey, priests can establish themselves abroad and bring the teachings of Hellas to those who have scarcely heard them. The work is patient: sermons must be understood, customs explained, and the confidence of local families earned. A purse can send a preacher down the road; it cannot make every listener believe by sunset.

Sponsorship costs 50 gold and 25 political influence. A foreign Helluvian country in communion gains +25% pop conversion speed for 1,825 days through normal conversion. The issuer may sponsor one mission every 365 days; active missions cannot be renewed early. No pops convert instantly.

### The Omostthanat

Here the ledger gives way to a map. The cleric spreads it across the table and weighs down one corner with an empty cup. When Hellas makes his will known, we are told, the Shannah may summon an Omostthanat. Throughout the faithful lands, rulers must then decide whether their devotion is best expressed in soldiers, money, or a particularly convincing explanation of why neither can presently be spared.

The Swords of Hellas do not assemble in an afternoon. Messengers must ride, provisions must be purchased, and promises must survive the arrival of an actual departure date. Across the frontier, the intended foe has messengers of its own.

The Omostthanat decision opens a free council; confirmation costs 250 gold and 50 political influence, with 180 days of preparation and a 3,650-day cooldown. Only one worldwide expedition can be prepared or active. The Shannah must be independent, at peace, and free of civil war. Targets must be independent non-Helluvian countries without civil war, within diplomatic range and either neighboring or within 250 capital-distance units; allies and truce partners are excluded. Eligible Helluvian realms may pledge, donate, or decline; the defender may seek support. Pledges are checked at launch. Conquest uses negotiated peace, verified military service earns religious rewards, and eligible retained conquests may receive postwar conversion missions. Review the Omostthanat records the expedition's progress.

### A Crown Beneath Condemnation

The great doors have been thrown open, but the messengers waiting outside the Apostolic Palace have heard nothing resembling a blessing. Before the assembled clergy, the Shannah <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code> has pronounced judgment upon <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code> and the realm of <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code>. The sentence is excommunication. Copies bearing the authority of <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code> are already being carried to the courts of the faithful.

For the condemned ruler, the trouble will scarcely end with an angry letter. Priests must explain the decree to their congregations, subjects must wonder where obedience leaves their souls, and foreign kings may discover that a quarrel they have nursed for years is now a sacred cause. A throne can command silence in its own hall; it is rather harder to command what people whisper after prayers.

### The Sentence Withdrawn

A second proclamation has followed the first, and this time the messengers have considerably better news for <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code>. The Shannah <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code>, speaking with the authority of <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code>, has withdrawn the sentence against the country ruled by <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code>. The condemnation is to be set aside; the decree that troubled so many consciences is no longer in force.

At court, the pardon will doubtless be described as the natural outcome of a most reasonable dispute. Elsewhere, priests will find gentler words for their next sermons, and rulers who were considering a conveniently righteous war must seek another justification. There are wounds a letter cannot close, but the palace has at least stopped pressing its seal into them.

### A Letter of Sacred Favor

A letter bearing the seal of the Apostolic Palace has arrived at the court of <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code>. The Shannah <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code> has sent an Apostolic Blessing from <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code> to <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code>, commending the realm to the favor of Hellas. A court that receives such a letter generally discovers an urgent need to have it read aloud more than once.

The clergy are preparing their observances with renewed confidence, and the ruler's supporters are already discussing what this recognition says about their sovereign's devotion. Those less impressed by the court may still take comfort in the ceremonies. It is agreeable, after all, to be told that the heavens have remembered one's country kindly.

### Heaven and the Crown

A crown can be inherited, seized, or disputed for generations; a favorable word from the Shannah is another matter entirely. Today, <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code> of <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code> has formally recognized the crown of <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code>, sovereign of <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code>. The proclamation leaves little room for doubt about which claimant the palace considers worthy of obedience.

Supporters of the monarch have greeted the news with the satisfaction of people whose opinion has just acquired divine approval. Any rivals will have to explain why the head of the Helluvian faith has come to a different conclusion. The recognized court, meanwhile, has every reason to remember who supplied so useful a letter.

### The Weight of Forgiveness

The envoys of <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code> have received the answer for which they came. The Shannah <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code> of <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code> has granted absolution to the realm of <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code>, and the envoys have been entrusted with the letter of pardon. Whatever accounts of the country's conduct reached the palace, its ruler may now point to a rather distinguished authority willing to speak of forgiveness.

Those who have suffered at the country's hands may find this difficult to appreciate. A proclamation does little for a trampled field, and the dispossessed are seldom impressed by the eloquence of the victorious. Yet at court, a pardon under the Apostolic seal carries weight; accusations that once passed unchallenged may now meet the reply that the matter has been heard before the Shannah.

### Provisions for the Faithful

The clergy bound for <code>[SCOPE.sCountry('omni_papal_target_country').GetName|T]</code> have at last secured their provisions, their letters, and enough beasts to carry the baggage. Their journey has the backing of the Shannah <code>[SCOPE.sChar('omni_papal_shannah').GetName|Y]</code> of <code>[SCOPE.sCountry('omni_papal_actor_country').GetName|T]</code>, who has endowed a Holy Mission to work in the lands ruled by <code>[SCOPE.sChar('omni_papal_target_ruler').GetName|Y]</code>. The faithful have much to say about the importance of the undertaking; the quartermaster would prefer to know when everyone intends to depart.

Soon there will be unfamiliar voices preaching the word of Hellas in village squares and market streets. Some listeners will be curious, others suspicious, and a good many occupied with the business of earning supper. The missionaries have been given the means to remain long enough to make their case. What becomes of their sermons will depend upon more than the generosity of the palace.

### The Shannah Offers Recognition

The Shannah <code>[SCOPE.sChar('omni_crown_offer_shannah').GetName|Y]</code> offers to recognize our crown. The offer is open for 30 days.

Gain +10 legitimacy and mutual +25 opinion with all other landed Helluvian realms while the monarch remains on the throne. If the offer is accepted, the recipient pays 25 political influence and the Shannah pays 10 political influence.

## omni helluvian court

*Mod source `localization/english/Omniluxia/omni_helluvian_court_l_english.yml`*

### Choose a country

Choose an eligible realm. Selection is free; confirmation checks the current ruler, costs and requirements again.

### Issue the proclamation.

The proposed recipient is <code>[SCOPE.sC('omni_hc_recipient').GetName]</code>. Review the consequences before confirming. No resources have been spent yet.

### Petition for Excommunication

Submit an excommunication petition for 85 Favor, spent immediately even if refused. Your selected country must still be eligible on submission.

### Call an Omostthanat

Choose a valid non-Helluvian crusade target. Existing range, treaty, preparation, funding and expedition-lock rules apply. Selection is free; funding is charged only on confirmation.

### omni hc crown confirm

<code>$omni_hc_confirm_desc$</code>

If the offer is accepted, the recipient pays 25 political influence and the Shannah pays 10 political influence. Gain +10 legitimacy and mutual +25 opinion with all other landed Helluvian realms while the monarch remains on the throne.

## omni recognition

*Mod source `localization/english/Omniluxia/omni_recognition_l_english.yml`*

### omni recognition 10

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our declaration has left <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> in a handsome leather case, accompanied by two guards and a priest who insists upon carrying it himself. We have recognized the reigning Shannah as the spiritual head of the Helluvian faithful.

The document is remarkably brief. The arguments over which title to write first were not. Our envoy assures us that every courtesy has been observed, and that the clerks at the Shahanat will have no excuse to misplace our name.

May Hellas find this a pleasing display of unity. Our neighbours will certainly find something to say about it.

### omni recognition 20

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the court has prepared our answer to the Shannah. We acknowledge Hellas, the faithful, and the many learned persons who disagree with one another in His service. We do not acknowledge that every disagreement must be settled in one particular audience chamber.

Our envoy read this twice before asking whether he ought to take his fastest horse. The priests at <code>[ROOT.GetCountry.GetCapital.GetName|G]</code> have already divided into those who praise our courage and those who would prefer to discuss it somewhere quieter.

The Shahanat will notice the empty place beside our name. Let it notice.

### omni recognition 100

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our scribes have reached the sentence recognizing the Shannah. Here the quills have stopped. Not for want of ink, you understand, but because several councillors have discovered that the word provided may be inserted into almost any declaration of loyalty.

One priest points to the temple roof, through which Hellas has lately seen rather more of the congregation than the congregation would wish. Another asks for learned teachers to strengthen the Inner Flame among our people. The keepers of our local shrines have a different concern: they would like assurance that a new seal at the Shahanat will not make their fathers' customs a crime.

Our messenger is waiting. Which request shall he carry with our recognition?

### omni recognition 110

Your Holiness, an envoy from <code>[SCOPE.sC('omni_hc_negotiator').GetName]</code> has arrived with a declaration of recognition. He has also brought a second sheet, which he describes as a small clarification. It is longer than the declaration.

<code>[SCOPE.sC('omni_hc_negotiator').Custom('omni_hc_concession_description')]</code>

The envoy speaks warmly of Hellas, the unity of the faithful, and his ruler's profound respect for our office. He then places the clarification directly beneath our writing hand. Our clerks admire his confidence. Some of them are already preparing a refusal.

Will we purchase agreement with a reasonable kindness, or teach this court that spiritual obedience is not priced by the sheet?

### omni recognition 120

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, our envoy has returned from the Shahanat. He has brought back our declaration, our request, and a painstaking account of how courteously both were refused.

The Shannah speaks of the unity of the faithful. His clerks speak of precedent. Neither has sent what we asked for. The priest concerned with our leaking roof has expressed a view of precedent which I shall spare Your Majesty.

We must now decide whether our condition was a request between friends or a matter upon which our recognition truly depends. The messenger has not yet unpacked his saddlebag.

### omni recognition 130

My <code>[ROOT.GetCountry.GetRulerTitle]</code>, the messenger from the Shahanat has arrived! This time his case contains a declaration bearing the Shannah's seal, and our clarification has somehow become a solemn understanding between two devoted servants of Hellas.

<code>[SCOPE.sC('omni_hc_negotiator').Custom('omni_hc_concession_description')]</code>

Our priests are pleased, our clerks are taking copies, and the envoy who suggested the word provided has begun to look insufferably satisfied. We have given the Shannah our recognition, and received something more useful than a lecture in return.

Let the faithful hear that their rulers have found agreement. There is no need to tell them how many sheets it required.

### omni recognition concession 1

Our ruler requests 50 Gold from the Shahanat to restore the temples of our realm. The money must come from the Shahanat's treasury.

### omni recognition concession 2

Our ruler requests a mission of learned priests. For five years, their teaching will increase our realm's conversion speed by 10%.

### omni recognition concession 3

Our ruler requests a written protection of local religious customs. For five years, this settlement will grant 5% happiness to pops of our state religion.

### Teachers Beneath the Seal

A mission of religious teachers was secured as a condition of recognizing the reigning Shannah.

### The Customs Beneath Our Roof

The Shannah has acknowledged local religious customs in a negotiated recognition settlement.

## omni pastoral council

*Mod source `localization/english/Omniluxia/omni_pastoral_council_l_english.yml`*

### The Pastoral Council Opens

Sixty days after the summons left the Apostolic Palace, the result now fills every guest chamber in the city: bishops with too much luggage, envoys with too many instructions, and a procession of secretaries who have each been told their master's seat is the one nearest the Shannah. Somewhere in the palace a steward is quietly counting the wine.

A council is not merely a gathering of the pious. It is the faithful world in miniature: who comes, who sends an observer, and who conspicuously stays at home are all statements, and everyone present is keeping score.

### Word from the Pastoral Council

Couriers from <code>[SCOPE.sCountry('omni_pc_host').GetName|T]</code> arrive with sealed copies of the council's acts. The Shannah <code>[SCOPE.sChar('omni_pc_shannah').GetName|Y]</code> has convened the faithful, and the faithful have, after a great deal of argument about seating, agreed on something.

### A Firebrand at the Council

On the council's last morning, a provincial bishop seized the lectern and spoke for an hour against the luxury of the palace, the laxity of the clergy and, by heavy implication, the person of the Shannah. Half the hall was scandalized. The other half was taking notes. Copies of the sermon are already leaving the city faster than the delegates.

### The Firebrand's Sermon Rallies the Faithful

The bishop's sermon has done something nobody expected: it made the Shannah look magnanimous. Congregations that came to hear criticism heard instead that the palace let the criticism be spoken, and they have drawn their own conclusions.

### The Sermon Becomes a Scandal

The bishop's words have found an audience in every court that ever resented the Shahanat. Pamphlets name names. Some of the names are even correct.

### A Quarrel over Precedence

The delegations of <code>[SCOPE.sCountry('omni_pc_rival_a').GetName|T]</code> and <code>[SCOPE.sCountry('omni_pc_rival_b').GetName|T]</code> have refused to enter the closing liturgy, because neither will walk behind the other. Each has produced a scroll proving its precedence. Both scrolls are very old and, the palace archivists murmur, both are forgeries. Whatever the Shannah decides, one court will remember it fondly and the other will not.

### A Miracle at the Closing Liturgy

As the final hymn ended, witnesses swear, the lamps above the altar flared without any hand to trim them and stayed bright until dawn. A dozen bishops saw it. Forty claim to have seen it. By tomorrow there will be hundreds. The palace sacristan suspects a draft, but has wisely kept that to himself.

### A Miracle Is Proclaimed

Couriers from <code>[SCOPE.sCountry('omni_pc_host').GetName|T]</code> bring astonishing news: at the close of the Shannah <code>[SCOPE.sChar('omni_pc_shannah').GetName|Y]</code>'s Pastoral Council, the altar lamps burned unattended through the night. The proclamation does not mention drafts.

### A Heretical Tract

A slim, anonymous pamphlet has appeared under the doors of half the delegates' lodgings. It argues, with irritating clarity, that the Creator of All Things That Can Never Be Known cannot meaningfully be spoken for by anyone, including the Shannah. Several delegates have read it twice.

### The Tract Refuted

The palace's best theologian took the pamphlet apart line by line before the assembled delegates. By the end, even its admirers were pretending they had only read it in order to condemn it.

### The Debate Goes Badly

The palace's champion was learned, eloquent and, unfortunately, wrong about a key passage of scripture, as a junior delegate pointed out to general delight. The pamphlet now circulates with a new preface describing the debate.

### Summon the Faithful

The secretaries have prepared the letters already, which suggests they expected this. Each bears the seal of the Apostolic Palace and the same courteous phrase: the Shannah requests the presence of the faithful at a Pastoral Council in sixty days.

Requests from the palace are seldom refused lightly. Every Helluvian court that receives one must now decide whether to send a delegation with gifts, a handful of observers, or a refusal it will have to explain later. Courts that contest the Shannah may prefer to send someone who will not admit to being there at all.

Sending the summons is free and starts the three-year cooldown. When the council opens you will choose its agenda for 25 political influence; keep it in reserve. Excommunicated realms are not invited.

### A Summons from the Apostolic Palace

A courier in palace colors has delivered a letter sealed by the Shannah <code>[SCOPE.sChar('omni_pc_shannah').GetName|Y]</code> of <code>[SCOPE.sCountry('omni_pc_host').GetName|T]</code>. The faithful are summoned to a Pastoral Council, to open in about sixty days. The letter is warm, brief and entirely clear that the palace will remember who came.

### The Council Calls for Our Vote

A letter bearing our delegation's seal arrives from the Apostolic Palace. Beneath the painted vaults, the Shannah has laid an agenda before the assembled realms. The herald now calls for our vote.

Instruct our delegates to support or oppose the proposal below. The ballot closes in thirty days; silence is an abstention. Only full delegations vote. A majority against defeats the proposal; a tie favors the Shannah.

### The Council Disperses

The doors of the Apostolic Palace stand open. Bishops descend the steps in small, quarrelling groups; the secretaries carry away their unfinished acts. The Shannah has closed the gathering without adopting a decree.

Our envoys return with their seals unbroken. No council rewards were granted, and the 50 gold spent on our delegation is not returned. If a ballot was held, its count appears below; otherwise, the gathering closed before a proposal reached the delegates.
