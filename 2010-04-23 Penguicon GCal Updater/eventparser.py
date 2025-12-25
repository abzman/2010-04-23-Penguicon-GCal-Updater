import os
import calendar
try:
  from xml.etree import ElementTree
except ImportError:
  from elementtree import ElementTree
import gdata.calendar.service
import gdata.service
import atom.service
import gdata.calendar
import atom
import getopt
import sys
import string
import time

# Login as someone
email = 'abzman3000'
password = 'pkmnpkmn'
calendar_service = gdata.calendar.service.CalendarService()
calendar_service.email = email
calendar_service.password = password
calendar_service.source = 'somewhere'
calendar_service.ProgrammaticLogin()


def InsertSingleEvent(calendar_service, title, content, where, start_time, end_time):
  event = gdata.calendar.CalendarEventEntry()
  event.title = atom.Title(text=title)
  event.content = atom.Content(text=content)
  event.where.append(gdata.calendar.Where(value_string=where))
  event.when.append(gdata.calendar.When(start_time=start_time, end_time=end_time))
  new_event = calendar_service.InsertEvent(event, '/calendar/feeds/l8dhrl0jjgrsbvfk5ffmjagnh0%40group.calendar.google.com/private/full')
  print 'New single event inserted: %s' % (new_event.id.text,)
  print '\tEvent edit URL: %s' % (new_event.GetEditLink().href,)
  print '\tEvent HTML URL: %s' % (new_event.GetHtmlLink().href,)



os.system("wget -N http://www.penguicon.org/events.php");



title = []
presenter = []
start_time = []
end_time = []
location = []
track = []
description = []

fd = open('events.php','r')
event_list = fd.readlines()
fd.close()

for i in range(len(event_list)):
  event_list[i] = event_list[i].strip('\n')
  event_list[i] = event_list[i].strip('\t')
for i in range(len(event_list)):
  if (event_list[i][0:12] == "<TD><STRONG>"): # found event
    if (event_list[i][0:26] == "<TD><STRONG></STRONG></TD>"):
      break
    event_list[i] = event_list[i].replace("<TD><STRONG>","")  # parse title
    event_list[i] = event_list[i].replace("</STRONG></TD> ","")
    title.append(event_list[i])
    i = i+1

    event_list[i] = event_list[i].replace("<TD><I>","") # found presenters
    event_list[i] = event_list[i].replace("<BR />",",")
    event_list[i] = event_list[i].replace("</I></TD> ","")
    presenter.append(event_list[i])
    i = i+1

    event_list[i] = event_list[i].replace("<TD>","") # found time
    event_list[i] = event_list[i].replace("</TD>","")
    temp_time = ""
    temp_time += "2010-"
    if (event_list[i][:1] == 'A'):
      temp_time += '04-'
      event_list[i] = event_list[i][6:]
      temp_time += event_list[i][:2]
      event_list[i] = event_list[i][9:]
    else:
      temp_time += '05-0'
      event_list[i] = event_list[i][4:]
      temp_time += event_list[i][:1]
      event_list[i] = event_list[i][8:]
    temp_time += 'T'
    if ((event_list[i][:2] == '12') and (event_list[i][-3:-2] == 'a')):
      event_list[i] = '0' + event_list[i][2:]
    if ((event_list[i][:2] == '12') and (event_list[i][-3:-2] == 'p')):
      event_list[i] = event_list[i][:-3] + "am "

    if (event_list[i][1:2] == ':'):
      if (event_list[i][-3:-2] == 'p'):
        temp_time += str(int(event_list[i][:1]) + 12)
      else:
        temp_time += '0'
        temp_time += event_list[i][:1]
      event_list[i] = event_list[i][2:]
    else:
      if (event_list[i][-3:-2] == 'p'):
        temp_time += str(int(event_list[i][:2]) + 12)
      else:
        temp_time += event_list[i][:2]
      event_list[i] = event_list[i][3:]
    temp_time += ':'
    temp_time += event_list[i][:2]
    temp_time += ':00.000-04:00'
    start_time.append(temp_time)    
    i = i+1

    event_list[i] = event_list[i].replace("<TD>","") # found duration
    temp_min = 0
    if (event_list[i][1:2] == 'h'):
      temp_hours = int(event_list[i][:1])
      if (event_list[i][2:4].isdigit()):
        temp_min = int(event_list[i][2:4])
    else:
      temp_hours = int(event_list[i][:2])
      if (event_list[i][2:4].isdigit()):
        temp_min = int(event_list[i][3:5])
    end_time.append(time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(calendar.timegm(time.strptime(temp_time[:-10], "%Y-%m-%dT%H:%M:%S")) + temp_min*60 + temp_hours*3600))[:-1] + '-04:00')
    i = i+1
    
    event_list[i] = event_list[i].replace("<TD>","") # found location
    event_list[i] = event_list[i].replace("</TD> ","")
    location.append(event_list[i])
    i = i+1


    if(event_list[i][30:33] == 'ani'): # found track
      track.append('Anime')
    elif(event_list[i][30:33] == 'vid'):
      track.append('Video Gaming')
    elif(event_list[i][30:33] == 'med'):
      track.append('Media')
    elif(event_list[i][30:33] == 'web'):
      track.append('Webcomics')
    elif(event_list[i][30:33] == 'cos'):
      track.append('Costuming')
    elif(event_list[i][30:33] == 'lif'):
      track.append('Life')
    elif(event_list[i][30:33] == 'mus'):
      track.append('Music')
    elif(event_list[i][30:33] == 'diy'):
      track.append('DIY')
    elif(event_list[i][30:33] == 'foo'):
      track.append('Food')
    elif(event_list[i][30:33] == 'lit'):
      track.append('Literature')
    elif(event_list[i][30:33] == 'sci'):
      track.append('Science')
    elif(event_list[i][30:33] == 'eco'):
      track.append('Eco')
    elif(event_list[i][30:33] == 'gam'):
      track.append('Gaming')
    elif(event_list[i][30:33] == 'may'):
      track.append('Mayhem')
    elif(event_list[i][30:33] == 'tec'):
      track.append('Tech')
    else:
      track.append('None')
    i = i+3


    event_list[i] = event_list[i].replace(''' <TD COLSPAN="7"><FONT SIZE="-1" COLOR="#666666" >''',"") # found description
    event_list[i] = event_list[i].replace('''<BR /></FONT></TD> ''',"")
    description.append(event_list[i])


# ****Create the calendar****

#calendar = gdata.calendar.CalendarListEntry()
#calendar.title = atom.Title(text='Penguicon')
#calendar.summary = atom.Summary(text='This calendar contains penguicon events')
#calendar.where = gdata.calendar.Where(value_string='Troy')
#calendar.color = gdata.calendar.Color(value='#2952A3')
#calendar.timezone = gdata.calendar.Timezone(value='America/New_York')
#calendar.hidden = gdata.calendar.Hidden(value='false')
#new_calendar = calendar_service.InsertCalendar(new_calendar=calendar)

for i in range(len(title)):
  print title[i]
  print presenter[i]
  print start_time[i]
  print end_time[i]
  print location[i]
  print track[i]
  print description[i]
  InsertSingleEvent(calendar_service, title[i], "Presenter: " + presenter[i] + '\n' + "Track: " + track[i] + '\n\n' + description[i], location[i], start_time[i],end_time[i])







