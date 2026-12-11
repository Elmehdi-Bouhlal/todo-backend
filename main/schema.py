import strawberry

from apps.tasks.graphql.mutations import TaskMutations
from apps.tasks.graphql.queries import TaskQueries


@strawberry.type
class Query(TaskQueries):
    pass


@strawberry.type
class Mutation(TaskMutations):
    pass


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
)
