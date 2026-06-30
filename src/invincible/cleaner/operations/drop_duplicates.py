from .base import CleaningOperation
from invincible.cleaner.models.anomaly import *

class DropDuplicates(CleaningOperation):
    name = __name__
    description = "drops the duplicates in the dataset."

    def apply(self, context):
        self._builder.name(self.name)
        self._builder.description(self.description)
        self._builder.mark_start()

        before = len(context.dataframe)
        context.dataframe = context.dataframe.drop_duplicates()
        after = len(context.dataframe)
        removed = before - after

        if (removed > 0):
            context.report_builder.anomaly(
                anomaly=Anomaly(
                    atype=AnomalyType.DUPLICATED_ROWS,
                    status=AnomalyStatus.FIXED,
                    severity=Severity.LOW,
                    occurrences=removed,
                )
            )

        self._builder.mark_end()
        self._builder.table_before(before, len(context.dataframe.columns))
        self._builder.table_after(after, len(context.dataframe.columns))
        self._builder.anomalies_found(removed)
        self._builder.anomalies_fixed(removed)

        op_report = self._builder.build()
        context.report_builder.operation(op_report)

        return context