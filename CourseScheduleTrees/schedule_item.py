class ScheduleItem:
    def __init__(self, subject, catalog, section,
                 instructor, meeting_time, room):

        self.subject = subject
        self.catalog = catalog
        self.section = section
        self.instructor = instructor
        self.meeting_time = meeting_time
        self.room = room

    def key(self):
        return f"{self.subject}-{self.catalog}-{self.section}"

    def __str__(self):
        return (
            f"{self.subject} {self.catalog}-{self.section} | "
            f"{self.instructor} | "
            f"{self.meeting_time} | "
            f"{self.room}"
        )
