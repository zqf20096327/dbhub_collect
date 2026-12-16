# **Tidbits: Social Journaling Database**

CSC 4480-002 \| Final Project

Morgan Lin, Leena Fadul, Leyla Dickinson

*Know who they are, not just what they post.*

Social media makes it easier than ever to share our lives, but does it actually help us get to know each other? We constantly scroll through photos, stories, and updates, sharing everything from major milestones to carefully curated snapshots of our lives. We can have hundreds of friends and followers yet still feel disconnected, often knowing what someone does rather than who they really are.

Our journaling app aims to bridge that gap through small, meaningful moments called Tidbits. Users can share everyday thoughts, experiences, photos, songs, or anything that gives others a glimpse into their personality. Entries can be kept private or shared with friends, creating a more personal way to connect without the pressure of constantly posting or maintaining a curated online presence.

Tidbits is a social journaling app where users can record one small moment each day. Each post, or “tidbit,” can contain text, photos, songs, links and ratings in a specific order. Users can also follow each other, react to posts, leave comments and choose weekly favorites. For our project, we designed and implemented the database in Oracle SQL and built an optional web app using the same schema and sample data.

# **I. Project files**

* tidbits\_final.sql – Oracle SQL script that drops and creates the tables, inserts sample data, runs the queries and tests the constraints.  
* tidbits\_er\_chen.drawio – Final ER diagram in Chen notation (open in draw.io).  
* index.html – Optional web app that runs SQLite in the browser using the same tables and data.  
* screenshots/ – Screenshots of the executed queries and constraint test results.  
* README.md – Project README.

# **II. How to run the Oracle database**

Run the script in Oracle SQL Developer.

1. Open tidbits\_final.sql. If you are using Live SQL, paste the script into a worksheet.  
2. Run the entire script. In SQL Developer, press F5 (Run Script). In Live SQL, click Run.  
3. Check the output. You should see 10 “Table created” messages, the sample-data inserts, “Commit complete,” and the results for Q1–Q10. On the first run, the 10 DROP TABLE statements may report that the tables do not exist. The nine constraint tests at the end should also return errors. Both are expected.

You can run the script again, but it will drop and rebuild the tables each time. Any changes to the existing data will be lost.

Note: Q1 only returns a result on dates with a daily prompt (November 26, November 30, December 1 and December 2, 2026). On other dates, an empty result is expected.

# **III. Database design**

Our database has 10 tables: users, tidbit, content, content\_type, prompt, category, comments, reaction, follow and weekly\_favorite.

* **Central entity:** Each tidbit belongs to exactly one user.  
* **Weak entity:** content has no ID of its own. Its primary key is (tidbit\_id, position). When a tidbit is deleted, its content blocks are deleted through ON DELETE CASCADE.  
* **Many-to-many relationships:** follow represents a recursive relationship between users, while reaction connects users to tidbits. Both tables use composite primary keys.  
* **Lookup table:** content\_type defines the five content types: text, photo, song, link and rating.  
* **Optional relationships:** A tidbit’s prompt and category, as well as a weekly favorite’s tidbit, are nullable foreign keys.  
* **Derived attributes:** Streaks and follower, reaction and comment counts are calculated in queries rather than stored.

We enforce the 26 business rules through PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL and CHECK constraints. For example, usernames and emails must be unique, there can be only one prompt per date and one weekly favorite per user, category and week. Visibility must be public, followers or private; users cannot follow themselves; and each content block must have text or a link.

Note: We named the tables users and comments because USER and COMMENT are reserved words in Oracle.

# **IV. Sample data**

The script includes 4 users, 12 tidbits, 4 prompts, 5 categories, 5 content types, 18 content blocks, 9 comments, 13 reactions, 6 follows and 6 weekly favorites.

We included public, followers-only and private tidbits, a tidbit without a category, a weekly favorite without a tidbit and a five-day posting streak to test different cases. Photos are free images from Wikimedia Commons (credited in the script), and songs use Apple Music embed links. Media is stored as URLs in content.media\_url.

# **V. Queries**

The script includes 10 queries that demonstrate different features of the database:

**Q1:** Today’s daily prompt, using TRUNC(SYSDATE) to filter by date.

**Q2:** Public tidbits in a category, using JOIN and WHERE.

**Q3:** A user’s weekly favorites, using LEFT JOIN for the optional foreign key.

**Q4:** Most popular categories, using LEFT JOIN, GROUP BY and COUNT.

**Q5:** Journaling streaks, using the ROW\_NUMBER() window function and the gaps-and-islands technique.

**Q6:** Most-commented tidbits, using aggregation and FETCH FIRST 3 ROWS WITH TIES.

**Q7:** Reaction, comment and follower counts, calculated using correlated subqueries.

**Q8:** A specific tidbit and its content blocks in order, retrieving the weak entity.

**Q9:** A user’s feed, applying the visibility rule with a subquery on follow.

**Q10:** All photos and songs, using joins across multiple tables.

# **VI. Constraint tests**

Section 5 of the script includes nine inserts that intentionally violate business rules: a duplicate prompt date, duplicate category, duplicate weekly favorite, nonexistent user, self-follow, second tidbit on the same day, invalid visibility, empty content block and duplicate reaction. Each insert should fail with the expected ORA-00001, ORA-02291 or ORA-02290 error.

# **VII. Web app**

The web app is contained in a single file, index.html, built using HTML (page structure), CSS (design and layout), and JavaScript (application logic). It uses sql.js, a browser-based version of SQLite, allowing the database to run directly in the browser without a separate server. An internet connection is required to load sql.js, photos, and embedded music players. AI tools were used to assist with backend debugging and frontend styling. 

The app was deployed on Netlify to make it easily accessible online without requiring users to download files or install additional software. 

The web app stores its data in browser memory, so refreshing the page restores the original sample data. The Oracle database is the permanent version.

# **VIII. How to run the web app (optional)**

Online: [Tidbits](https://tidbitz.netlify.app/#home)

To run it locally, double-click index.html and open it in Chrome, Edge, or Safari. An internet connection is necessary to load sql.js (the SQLite library), photos and song players.

The app creates the same 10 tables, constraints and sample data in the browser. The features are backed by actual SQL statements:

* **Posting:** INSERT INTO tidbit, followed by INSERT INTO content for each content block.  
* **Reactions, comments, follows and favorites:** INSERT and DELETE on reaction, comments, follow and weekly\_favorite.  
* **Editing a profile:** UPDATE users.  
* **Home and Explore feeds:** SELECT with the same visibility rule used in Q9.

To switch between users, use “you are” in the top-right corner. The Behind the App section displays the tables and an ER diagram generated from the foreign keys. It runs the project queries on live data and includes 20 business-rule tests that check both valid and invalid inserts while preserving the original data.

# **IX. Group contributions**

**Morgan Lin:** Designed the final ER diagram and relational schema. Developed and tested the complete Oracle SQL script, including all 10 tables, keys, constraints, sample data, queries, and business-rule tests. Integrated teammates’ SQL drafts into the final database and resolved design and syntax issues. Designed, built, and deployed the Tidbits web app using HTML, CSS, JavaScript, and sql.js on Netlify. Contributed to the presentation slides, conducted the live SQL and application demonstrations, and led development of the README.

**Leena Fadul:** Developed the project's business rules and contributed to the initial database design and implementation of core journaling features. Developed SQL drafts for tables and queries, assisted with SQL syntax corrections, and refined the visual layout and formatting of the ER diagram in Figma. Contributed to the project proposal, documentation, and presentation.

**Leyla Dickinson:** Developed initial SQL drafts for social features, including comments, reactions, follows, and their associated constraints. Developed SQL drafts, relational constraints, and queries supporting user interactions and engagement. Contributed to the project proposal, documentation, and presentation.

