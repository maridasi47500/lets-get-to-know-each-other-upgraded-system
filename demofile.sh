
mkdir templates 
python3 scaffold.py developpeur_specialite name
python3 scaffold.py programminglanguage name
python3 scaffold.py rencontre_technologique programminglanguage_id:references date title description
python3 scaffold.py rencontre_participants rencontre_technologique_id:references user_id:references
python3 scaffold.py book developpeur_specialite_id:references title author description pic:file
python3 scaffold.py job name developpeur_specialite_id:references  programming_language_id:references description date
python3 scaffold.py userapplyjob user_id:references job_id:references
python3 scaffold.py user username email password phone country_id:references
python3 scaffold.py country name
python3 scaffold.py voicechanger name
python3 scaffold.py bookhascomment content user_id:references book_id voicechanger_id:references voice
