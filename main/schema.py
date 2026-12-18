import strawberry
from strawberry_django.optimizer import DjangoOptimizerExtension

from apps.lists.graphql.mutations import ListMutations
from apps.lists.graphql.queries import ListQueries
from apps.tasks.graphql.mutations import TaskMutations
from apps.tasks.graphql.queries import TaskQueries


@strawberry.type
class Query(ListQueries,TaskQueries):
    pass


@strawberry.type
class Mutation(ListMutations, TaskMutations):
    pass


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
    extensions=[DjangoOptimizerExtension]
)
