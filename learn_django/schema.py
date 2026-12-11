import strawberry

from apps.tasks.graphql.mutations import TaskMutations
from apps.tasks.graphql.queries import TaskQueries
from apps.users.graphql.queries import UserQueries


@strawberry.type
class Query(TaskQueries, UserQueries):
    pass


@strawberry.type
class Mutation(TaskMutations):
    pass


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
)
