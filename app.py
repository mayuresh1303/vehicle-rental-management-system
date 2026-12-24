from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db
from datetime import date
app=Flask(__name__); app.secret_key='demo-secret'; init_db()
@app.route('/')
def dashboard():
 d=get_db(); stats={'vehicles':d.execute('select count(*) from vehicles').fetchone()[0],'available':d.execute("select count(*) from vehicles where status='Available'").fetchone()[0],'active':d.execute("select count(*) from rentals where status='Active'").fetchone()[0],'revenue':d.execute("select coalesce(sum(total_amount),0) from rentals where status='Completed'").fetchone()[0]}; recent=d.execute('select r.*,c.name customer,v.name vehicle from rentals r join customers c on c.id=r.customer_id join vehicles v on v.id=r.vehicle_id order by r.id desc limit 6').fetchall(); d.close(); return render_template('dashboard.html',stats=stats,recent=recent)
@app.route('/vehicles',methods=['GET','POST'])
def vehicles():
 d=get_db()
 if request.method=='POST':
  try: d.execute("insert into vehicles(name,category,plate,daily_rate) values(?,?,?,?)",(request.form['name'].strip(),request.form['category'],request.form['plate'].strip().upper(),float(request.form['rate']))); d.commit(); flash('Vehicle added successfully.','success')
  except Exception: flash('Check details; registration number must be unique.','error')
  d.close(); return redirect(url_for('vehicles'))
 rows=d.execute('select * from vehicles order by id desc').fetchall(); d.close(); return render_template('vehicles.html',vehicles=rows)
@app.route('/customers',methods=['GET','POST'])
def customers():
 d=get_db()
 if request.method=='POST':
  if request.form['name'].strip() and request.form['phone'].strip(): d.execute('insert into customers(name,phone,email) values(?,?,?)',(request.form['name'].strip(),request.form['phone'].strip(),request.form.get('email',''))); d.commit(); flash('Customer added.','success')
  else: flash('Name and phone are required.','error')
  d.close(); return redirect(url_for('customers'))
 rows=d.execute('select * from customers order by id desc').fetchall(); d.close(); return render_template('customers.html',customers=rows)
@app.route('/rentals',methods=['GET','POST'])
def rentals():
 d=get_db()
 if request.method=='POST':
  try:
   start=date.fromisoformat(request.form['start_date']); end=date.fromisoformat(request.form['end_date']); days=(end-start).days+1; v=d.execute("select * from vehicles where id=? and status='Available'",(request.form['vehicle_id'],)).fetchone()
   if days<1 or not v: flash('Choose an available vehicle and valid dates.','error')
   else: d.execute("insert into rentals(vehicle_id,customer_id,start_date,end_date,total_amount,status) values(?,?,?,?,?,'Active')",(v['id'],request.form['customer_id'],str(start),str(end),days*v['daily_rate'])); d.execute("update vehicles set status='Rented' where id=?",(v['id'],)); d.commit(); flash('Rental booking created.','success')
  except Exception: flash('Please enter valid booking details.','error')
  d.close(); return redirect(url_for('rentals'))
 rs=d.execute('select r.*,v.name vehicle,v.plate,c.name customer from rentals r join vehicles v on v.id=r.vehicle_id join customers c on c.id=r.customer_id order by r.id desc').fetchall(); vs=d.execute("select * from vehicles where status='Available'").fetchall(); cs=d.execute('select * from customers').fetchall(); d.close(); return render_template('rentals.html',rentals=rs,vehicles=vs,customers=cs)
@app.post('/rentals/<int:rid>/complete')
def complete(rid):
 d=get_db(); r=d.execute('select * from rentals where id=?',(rid,)).fetchone()
 if r and r['status']=='Active': d.execute("update rentals set status='Completed' where id=?",(rid,)); d.execute("update vehicles set status='Available' where id=?",(r['vehicle_id'],)); d.commit(); flash('Rental completed; vehicle is available.','success')
 d.close(); return redirect(url_for('rentals'))
@app.route('/reports')
def reports():
 d=get_db(); summary=d.execute('select status,count(*) count,coalesce(sum(total_amount),0) amount from rentals group by status').fetchall(); top=d.execute('select v.name,count(r.id) rentals,coalesce(sum(r.total_amount),0) revenue from vehicles v left join rentals r on r.vehicle_id=v.id group by v.id').fetchall(); d.close(); return render_template('reports.html',summary=summary,top=top)
if __name__=='__main__': app.run(debug=True)
