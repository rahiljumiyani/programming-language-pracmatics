// Contoh draf input Java Naming Convention DSL (Minggu 1)
# Mengacu pada JLS SE 17, Oracle Code Conventions, dan Google Java Style Guide

policy GoogleJavaStandard {
    rule for class {
        case UpperCamelCase;
        length 2 .. 64;
        forbid_char "$", "_";
        strict_acronym true;
    }

    rule for method {
        case lowerCamelCase;
        length 2 .. 64;
        forbid_char "$", "_";
        strict_acronym true;
    }

    rule for variable {
        case lowerCamelCase;
        length 2 .. 48;
        forbid_char "$";
        forbid_prefix "_", "$";
        allow_single_char "i", "j", "k", "x", "y";
        strict_acronym true;
    }

    rule for constant {
        case UPPER_SNAKE_CASE;
        length 2 .. 64;
        forbid_char "$";
        require_modifier static, final;
    }
}

validate using GoogleJavaStandard {
    public class OrderService {
        public static final constant int MAX_RETRY_COUNT;
        private variable List<Order> pendingOrders;
        private variable String[] activeRegions;

        public method void processOrder(param int orderId, param String customerName) {
            variable int i;
            final variable String orderStatus;
        }
    }
}
