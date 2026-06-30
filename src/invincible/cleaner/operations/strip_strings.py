from .base import CleaningOperation

class StripStrings(CleaningOperation):
    name = __name__
    description = "strip strings in a dataset."

    def apply(self, context):
        self._builder.name(self.name)
        self._builder.description(self.description)
        self._builder.mark_start()

        for column in context.dataframe.select_dtypes(include="object"):
            context.dataframe[column] = context.dataframe[column].str.strip()

        self._builder.mark_end()
        self._builder.table_before(context.dataframe.shape[0], context.dataframe.shape[1])
        self._builder.table_after(context.dataframe.shape[0], context.dataframe.shape[1])
        self._builder.anomalies_found(0)
        self._builder.anomalies_fixed(0)

        op_report = self._builder.build()
        context.report_builder.operation(op_report)

        return context