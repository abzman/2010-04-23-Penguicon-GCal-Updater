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
    
# ****Create the calendar****

calendar = gdata.calendar.CalendarListEntry()
#calendar.title = atom.Title(text='Penguicon')
#calendar.summary = atom.Summary(text='This calendar contains penguicon events')
#calendar.where = gdata.calendar.Where(value_string='Troy')
#calendar.color = gdata.calendar.Color(value='#2952A3')
#calendar.timezone = gdata.calendar.Timezone(value='America/New_York')
#calendar.hidden = gdata.calendar.Hidden(value='false')
#new_calendar = calendar_service.InsertCalendar(new_calendar=calendar)

#InsertSingleEvent(calendar_service, "new zone corrected penis", "penis content", "everywhere", '2010-04-22T16:00:00.000-04:00','2010-04-22T16:10:00.000-04:00')

feed = cal_client.GetAllCalendarsFeed()
print 'Printing allcalendars: %s' % feed.title.text
for i, a_calendar in zip(xrange(len(feed.entry)), feed.entry):
  print '\t%s. %s' % (i, a_calendar.title.text,)
